"""Subscription-only model calls with fresh processes, no tools, and persistent audit logs."""

import hashlib
import json
import os
import subprocess
import tempfile
import time
from pathlib import Path

SYSTEM = (
    "You are a text-only research model. Use only the supplied information. "
    "Never use tools or access files. Return only the requested JSON, without markdown."
)


def parse_json(text: str) -> dict:
    text = text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0].strip()
    value = json.loads(text)
    if not isinstance(value, dict):
        raise ValueError("Expected an object")
    return value


def call(prompt: str, model: str, log_dir: Path) -> dict:
    key = hashlib.sha256((SYSTEM + model + prompt).encode()).hexdigest()
    destination = log_dir / f"{key}.json"
    if destination.exists():
        record = json.loads(destination.read_text())
        if record["status"] == "ok":
            return record
    log_dir.mkdir(parents=True, exist_ok=True)
    command = [
        "claude",
        "--safe-mode",
        "-p",
        "--model",
        model,
        "--tools",
        "",
        "--strict-mcp-config",
        "--mcp-config",
        '{"mcpServers":{}}',
        "--no-session-persistence",
        "--disable-slash-commands",
        "--output-format",
        "json",
        "--system-prompt",
        SYSTEM,
    ]
    env = {
        k: v
        for k, v in os.environ.items()
        if k not in ["ANTHROPIC_API_KEY", "OPENAI_API_KEY", "CODEX_API_KEY", "CLAUDECODE"]
    }
    record = {
        "model_requested": model,
        "prompt_hash": key,
        "prompt": prompt,
        "system_prompt": SYSTEM,
        "billing": "subscription; reported USD is list-price estimate",
        "started_at": time.time(),
        "command": command,
    }
    start = time.monotonic()
    try:
        # The model receives stdin only, never the project directory or scoring files.
        with tempfile.TemporaryDirectory(prefix="nlp-text-only-") as directory:
            process = subprocess.run(
                command,
                input=prompt,
                text=True,
                capture_output=True,
                cwd=directory,
                env=env,
                timeout=180,
                check=False,
            )
        record.update(stdout=process.stdout, stderr=process.stderr, returncode=process.returncode)
        if process.returncode:
            raise ValueError(f"CLI exited {process.returncode}")
        result = json.loads(process.stdout)
        if result.get("is_error") or result.get("num_turns", 0) != 1:
            raise ValueError("Model error or unexpected multi-turn execution")
        actual = list(result.get("modelUsage", {}))
        if actual != [model]:
            raise ValueError(f"Unexpected model routing: {actual}")
        record.update(
            status="ok",
            output=parse_json(result["result"]),
            model_actual=actual,
            usage=result.get("usage"),
            estimated_list_price_usd=result.get("total_cost_usd"),
        )
    except (ValueError, KeyError, subprocess.TimeoutExpired) as error:
        record.update(status="error", error=str(error))
    record["seconds"] = time.monotonic() - start
    temporary = destination.with_suffix(".tmp")
    temporary.write_text(json.dumps(record, indent=2))
    temporary.replace(destination)
    return record
