"""Subscription Codex inference with disabled leaf tools and a failed-closed wrapper."""

import hashlib
import json
import subprocess
import tempfile
import time
from pathlib import Path

from experiment.backend import SYSTEM, parse_json
from experiment.codex_probe import clean_environment

MODELS = ["gpt-6-luna", "gpt-6.1-sol"]
CLI = Path("tmp/codex-standalone/node_modules/.bin/codex").resolve()
DISABLED = [
    "shell_tool",
    "apps",
    "hooks",
    "multi_agent",
    "skill_search",
    "in_app_browser",
    "goals",
    "image_generation",
    "sleep_tool",
    "view_image",
    "plugins",
    "memories",
    "code_mode_host",
    "computer_use",
    "browser_use",
    "browser_use_external",
    "workspace_dependencies",
    "tool_suggest",
    "incremental_tools",
    "default_mode_request_user_input",
]
SETTINGS = [
    'web_search="disabled"',
    "project_doc_max_bytes=0",
    'model_reasoning_effort="medium"',
    "agents.enabled=false",
    "features.code_mode.enabled=false",
    "orchestrator.mcp.enabled=false",
    "cloud.skills.enabled=false",
    "tools.update_plan.enabled=false",
    "tools.experimental_request_user_input.enabled=false",
]
GUARD = "Code Mode is unavailable because code-mode host is disabled."


def command(model: str, instructions: Path) -> list[str]:
    if model not in MODELS:
        raise ValueError("Unapproved model")
    result = [
        str(CLI),
        "--no-daemon",
        "exec",
        "--ignore-user-config",
        "--skip-git-repo-check",
        "--ephemeral",
        "--json",
        "-s",
        "read-only",
        "-m",
        model,
    ]
    for feature in DISABLED:
        result += ["--disable", feature]
    result += ["--enable", "skip_host_skill_discovery"]
    for setting in SETTINGS + [f"model_instructions_file={json.dumps(str(instructions))}"]:
        result += ["-c", setting]
    return result


def extract(stdout: str, stderr: str) -> tuple[str, dict]:
    events = [json.loads(line) for line in stdout.splitlines() if line.strip()]
    messages, completed = [], []
    guard_seen = False
    for event in events:
        kind = event["type"]
        if kind == "turn.completed":
            completed.append(event)
        elif kind == "error" and event.get("message", "").startswith("Reconnecting..."):
            # The official CLI can recover transport errors and still complete once.
            continue
        elif kind == "item.completed":
            item = event["item"]
            if item["type"] == "agent_message":
                messages.append(item["text"])
            elif item["type"] == "error" and (
                item["message"].startswith(
                    "Under-development features enabled: skip_host_skill_discovery."
                )
                or item["message"].startswith(GUARD)
                or item["message"].startswith("Falling back from WebSockets to HTTPS transport.")
            ):
                guard_seen |= item["message"].startswith(GUARD)
            else:
                raise ValueError(f"Unexpected CLI item: {item['type']}")
        elif kind not in ["thread.started", "turn.started"]:
            raise ValueError(f"Unexpected CLI event: {kind}")
    # A missing fail-closed notice or runtime tool attempt invalidates the access setup.
    if not guard_seen or "codex_core::tools::router" in stderr:
        raise ValueError("Tool isolation guard missing or a tool was attempted")
    if len(messages) != 1 or len(completed) != 1:
        raise ValueError("Expected one final response and one completed turn")
    return messages[0], completed[0].get("usage", {})


def call(prompt: str, model: str, log_dir: Path) -> dict:
    signature = json.dumps([SYSTEM, model, prompt, DISABLED, SETTINGS], sort_keys=True)
    key = hashlib.sha256(signature.encode()).hexdigest()
    destination = log_dir / f"{key}.json"
    if destination.exists():
        record = json.loads(destination.read_text())
        # Keep the first completed answer, including malformed JSON, as a scored outcome.
        if record["terminal"]:
            return record
        history = log_dir / "attempts"
        history.mkdir(exist_ok=True)
        (history / f"{key}-{record['started_at']}.json").write_text(destination.read_text())
    log_dir.mkdir(parents=True, exist_ok=True)
    record = {
        "model_requested": model,
        "model_actual": None,
        "prompt_hash": key,
        "prompt": prompt,
        "system_prompt": SYSTEM,
        "started_at": time.time(),
        "billing": "ChatGPT subscription; no paid API key",
        "terminal": False,
    }
    start = time.monotonic()
    try:
        with tempfile.TemporaryDirectory(prefix="nlp-openai-text-") as directory:
            instructions = Path(directory) / "instructions.txt"
            instructions.write_text(SYSTEM)
            cmd = command(model, instructions)
            record["command"] = cmd
            process = subprocess.run(
                cmd,
                input=prompt,
                text=True,
                capture_output=True,
                cwd=directory,
                env=clean_environment(),
                timeout=180,
                check=False,
            )
        record.update(stdout=process.stdout, stderr=process.stderr, returncode=process.returncode)
        if process.returncode:
            raise ValueError(f"CLI exited {process.returncode}")
        answer, usage = extract(process.stdout, process.stderr)
        record.update(terminal=True, answer=answer, usage=usage)
        record.update(output=parse_json(answer), status="ok")
    except (ValueError, KeyError, subprocess.TimeoutExpired) as error:
        record.update(status="error", error=str(error))
    record["seconds"] = time.monotonic() - start
    temporary = destination.with_suffix(".tmp")
    temporary.write_text(json.dumps(record, indent=2))
    temporary.replace(destination)
    return record
