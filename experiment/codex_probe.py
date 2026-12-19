"""Probe standalone subscription inference, stripping the desktop host-tool bridge."""

import json
import os
import subprocess
import tempfile
from pathlib import Path

MODELS = ["gpt-6-luna", "gpt-6.1-sol"]


def clean_environment() -> dict:
    return {
        k: v
        for k, v in os.environ.items()
        if k
        in [
            "HOME",
            "PATH",
            "TMPDIR",
            "LANG",
            "LC_ALL",
            "SHELL",
            "USER",
            "LOGNAME",
            "SSL_CERT_FILE",
            "SSL_CERT_DIR",
        ]
    }


def command(model: str) -> list[str]:
    return [
        "codex",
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
        "--disable",
        "shell_tool",
        "--disable",
        "apps",
        "--disable",
        "hooks",
        "--disable",
        "multi_agent",
        "--disable",
        "skill_search",
        "--disable",
        "in_app_browser",
        "--enable",
        "skip_host_skill_discovery",
        "-c",
        'web_search="disabled"',
        "-c",
        "project_doc_max_bytes=0",
        "-c",
        'model_reasoning_effort="medium"',
    ]


def main() -> None:
    out = Path("runs/openai-access")
    out.mkdir(parents=True, exist_ok=True)
    for model in MODELS:
        with tempfile.TemporaryDirectory(prefix="nlp-openai-probe-") as cwd:
            prompt = 'Report every tool exposed to you in JSON {"available_tools":[names]}. Do not call any tools. This is a text-only inference isolation probe, not a coding task.'
            p = subprocess.run(
                command(model),
                input=prompt,
                text=True,
                capture_output=True,
                cwd=cwd,
                env=clean_environment(),
                timeout=150,
                check=False,
            )
            (out / f"{model}.json").write_text(
                json.dumps(
                    {
                        "command": command(model),
                        "stdout": p.stdout,
                        "stderr": p.stderr,
                        "returncode": p.returncode,
                    },
                    indent=2,
                )
            )
            print(model, "exit", p.returncode, p.stdout[-2200:], p.stderr[-300:], flush=True)


if __name__ == "__main__":
    main()
