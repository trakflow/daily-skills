"""Optional CLI discovery checks. Each host uses a disposable user profile."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from threading import Timer
import time

from check import EXPECTED, ROOT, check


def codex_skills(command, options):
    # Wait for the handshake and for skills/list before closing the input stream.
    with tempfile.TemporaryFile() as log, subprocess.Popen(
        [command, "app-server", "--stdio"], stdin=subprocess.PIPE,
        stdout=subprocess.PIPE, stderr=log, **options
    ) as proc:
        timeout = Timer(30, proc.kill)
        timeout.start()

        def send(method, params, request_id=None):
            message = {"method": method, "params": params}
            if request_id is not None:
                message["id"] = request_id
            proc.stdin.write(json.dumps(message) + "\n")
            proc.stdin.flush()
            if request_id is not None:
                for line in proc.stdout:
                    reply = json.loads(line)
                    if reply.get("id") == request_id:
                        if "error" in reply:
                            raise RuntimeError(reply["error"])
                        return reply["result"]
                log.seek(0)
                raise RuntimeError(f"Codex stopped before replying to {method}. {log.read().decode()}")

        try:
            send("initialize", {"clientInfo": {"name": "daily_check", "version": "1.0.0"}}, 1)
            send("initialized", {})
            data = send("skills/list", {"cwds": [str(options["cwd"])], "forceReload": True}, 2)
            listing = data["data"][0]
            if listing["errors"]:
                raise RuntimeError(listing["errors"])
            return [s["name"] for s in listing["skills"]
                    if s["enabled"] and s.get("pluginId") == "daily@daily-skills"]
        finally:
            try:
                proc.stdin.close()
                proc.wait()
            finally:
                timeout.cancel()


def check_host(host, home):
    command = shutil.which(host)
    if not command:
        raise SystemExit(f"Cannot find {host} on PATH. Choose an installed CLI.")
    project = home / "project"
    project.mkdir()
    env = os.environ.copy()
    profile = home / "profile"
    profile.mkdir()
    env.update(HOME=str(home), USERPROFILE=str(home), CODEX_HOME=str(profile),
               CLAUDE_CONFIG_DIR=str(profile), PI_CODING_AGENT_DIR=str(profile),
               CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1", PI_OFFLINE="1", NO_COLOR="1")
    options = dict(cwd=project, env=env, encoding="utf-8")

    def run(*args, data=""):
        result = subprocess.run([command, *args], input=data, capture_output=True,
                                timeout=45, **options)
        if result.returncode:
            raise RuntimeError(f"{host} {' '.join(args)} failed. {result.stderr or result.stdout}")
        return result.stdout

    version = run("--version").strip()
    if host == "pi":
        run("install", str(ROOT))
        output = run("--mode", "rpc", "--offline", "--no-session",
                     data='{"id":"inventory","type":"get_commands"}\n')
        response = next(r for r in map(json.loads, output.splitlines()) if r.get("id") == "inventory")
        names = [c["name"] for c in response["data"]["commands"] if c["source"] == "skill"]
        prefix = "skill:"
    else:
        prefix = "daily:"
        run("plugin", "marketplace", "add", str(ROOT))
        if host == "claude":
            run("plugin", "install", "daily@daily-skills")
            installed = json.loads(run("plugin", "list", "--json"))
            daily = next(p for p in installed if p["id"] == "daily@daily-skills" and p["enabled"])
            report = json.loads(run("plugin", "validate", "--strict", "--json", daily["installPath"]))
            names = report["provides"]["skills"]
        else:
            run("plugin", "add", "daily@daily-skills")
            names = codex_skills(command, options)

    expected = sorted(prefix + name for name in EXPECTED)
    if sorted(names) != expected:
        raise ValueError(f"{host} discovery mismatch. Expected {expected}, got {sorted(names)}")
    print(f"{host} found all {len(names)} skills exactly once. Version: {version}")


def run_isolated(host):
    temp = tempfile.TemporaryDirectory(prefix="daily-check-")
    try:
        check_host(host, Path(temp.name))
    finally:
        # Windows can keep the profile open briefly after the CLI exits.
        deadline = time.monotonic() + 15
        while True:
            try:
                temp.cleanup()
                break
            except PermissionError as error:
                if getattr(error, "winerror", None) != 32 or time.monotonic() >= deadline:
                    raise
                time.sleep(0.25)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("hosts", nargs="*", help="pi, claude or codex (default: all three)")
    args = parser.parse_args()
    check()
    for name in args.hosts or ["pi", "claude", "codex"]:
        if name not in {"pi", "claude", "codex"}:
            parser.error(f"Unknown host: {name}")
        run_isolated(name)
