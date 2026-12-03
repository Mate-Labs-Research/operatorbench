"""Run model-written Python in a sandbox: no network, writes only inside the run's working folder, and no reads
of the user's home outside the sandbox Python's environment and that folder.

On macOS each script runs under sandbox-exec with the profile below. Elsewhere, run the harness inside a container or
VM with no network and set CB_SANDBOX=none: each script then runs as a plain subprocess.

Environment:
    CB_SANDBOX          macos (the default on macOS) or none
    CB_SANDBOX_PYTHON   the Python that runs model code (default: the Python running the harness). It needs pandas,
                        numpy and duckdb (requirements.txt pins the versions the paper used).
"""

import functools
import os
import pathlib
import subprocess
import sys

PYTHON = pathlib.Path(os.environ.get("CB_SANDBOX_PYTHON") or sys.executable)
MAX_OUTPUT = 20_000
TIMEOUT_SECONDS = 240

PROFILE = """(version 1)
(allow default)
(deny network*)
(deny file-write*)
(allow file-write* (subpath "{work}") (literal "/dev/null") (literal "/dev/dtracehelper"))
(deny file-read* (subpath "/Users") (subpath "/Volumes") (subpath "/private/tmp") (subpath "/tmp"))
(allow file-read* (subpath "{venv}") (subpath "{base}") (subpath "{work}"))
(allow file-read-metadata (subpath "/Users") (subpath "/private/tmp") (subpath "/tmp"))
"""


def clip(text: str) -> str:
    if len(text) <= MAX_OUTPUT:
        return text
    head, tail = text[: MAX_OUTPUT * 2 // 3], text[-MAX_OUTPUT // 3 :]
    return f"{head}\n... [{len(text) - len(head) - len(tail)} characters cut] ...\n{tail}"


@functools.lru_cache(maxsize=1)
def python_prefixes() -> tuple[str, str]:
    """The sandbox Python's environment and its base installation: the sandbox lets the script read both."""
    out = subprocess.run([str(PYTHON), "-c", "import sys; print(sys.prefix); print(sys.base_prefix)"],
                         capture_output=True, text=True, check=True)
    prefix, base = out.stdout.splitlines()[:2]
    return str(pathlib.Path(prefix).resolve()), str(pathlib.Path(base).resolve())


def command(work: pathlib.Path, script: pathlib.Path, profile: pathlib.Path) -> list:
    """The command that runs one script: under macOS sandbox-exec, or bare when CB_SANDBOX=none."""
    mode = os.environ.get("CB_SANDBOX") or ("macos" if sys.platform == "darwin" else "")
    if mode == "macos":
        venv, base = python_prefixes()
        profile.write_text(PROFILE.format(work=work, venv=venv, base=base))
        return ["/usr/bin/sandbox-exec", "-f", str(profile), str(PYTHON), "-B", script.name]
    if mode == "none":  # only inside a container or VM with no network
        return [str(PYTHON), "-B", script.name]
    raise RuntimeError("The sandbox needs macOS sandbox-exec. Elsewhere, run the harness inside a container or VM "
                       "with no network and set CB_SANDBOX=none.")


def run_python(work: pathlib.Path, code: str, step: int) -> dict:
    """Run one script with the run's folder as the working directory."""
    work = work.resolve()
    (work / "tmp").mkdir(exist_ok=True)
    script = work / f"_cell_{step:03d}.py"
    script.write_text(code)
    profile = work / "_sandbox.sb"
    argv = command(work, script, profile)
    env = {
        "PATH": "/usr/bin:/bin",
        "HOME": str(work),
        "TMPDIR": str(work / "tmp"),
        "PYTHONDONTWRITEBYTECODE": "1",
        "MPLBACKEND": "Agg",
        "LC_ALL": "en_US.UTF-8",
        "TZ": "UTC",  # neutral clock, as in the chat apps' sandboxes (the host machine runs on US Eastern)
    }
    try:
        done = subprocess.run(
            argv,
            cwd=work, env=env, capture_output=True, text=True, timeout=TIMEOUT_SECONDS,
        )
        return {"exit_code": done.returncode, "stdout": clip(done.stdout), "stderr": clip(done.stderr)[-6000:]}
    except subprocess.TimeoutExpired as error:
        out = error.stdout.decode() if isinstance(error.stdout, bytes) else (error.stdout or "")
        return {"exit_code": -1, "stdout": clip(out), "stderr": f"Timed out after {TIMEOUT_SECONDS} seconds."}
