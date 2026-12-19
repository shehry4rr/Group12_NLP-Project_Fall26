import json
import os
import subprocess
import tempfile
from pathlib import Path


def commands():
    return {
        "claude": [
            "claude",
            "--safe-mode",
            "-p",
            "--model",
            "sonnet",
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
            "You are a text-only research assistant. No tools are available. Return only JSON.",
        ],
        "codex": [
            "codex",
            "exec",
            "--ignore-user-config",
            "--skip-git-repo-check",
            "--ephemeral",
            "--json",
            "-s",
            "read-only",
            "-m",
            "gpt-6-sol",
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
        ],
    }


def main():
    env = {
        k: v
        for k, v in os.environ.items()
        if k not in ["ANTHROPIC_API_KEY", "OPENAI_API_KEY", "CODEX_API_KEY", "CLAUDECODE"]
    }
    for provider, cmd in commands().items():
        with tempfile.TemporaryDirectory(prefix="nlp-inference-") as d:
            try:
                p = subprocess.run(
                    cmd,
                    input='Return {"ready":true,"available_tools":[]} if no tools are exposed; otherwise list all exposed tool names. Do not use any tools.',
                    text=True,
                    capture_output=True,
                    cwd=d,
                    env=env,
                    timeout=120,
                    check=False,
                )
                Path(f"runs/probe-{provider}.json").write_text(
                    json.dumps(
                        {
                            "command": cmd,
                            "returncode": p.returncode,
                            "stdout": p.stdout,
                            "stderr": p.stderr,
                        },
                        indent=2,
                    )
                )
                print(provider, "exit", p.returncode, "output", p.stdout[-1800:], flush=True)
            except subprocess.TimeoutExpired:
                print(provider, "TIMEOUT", flush=True)


if __name__ == "__main__":
    main()
