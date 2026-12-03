"""Run model-written Python in a macOS sandbox: no network, writes only inside the run's
working folder, and no reads of the user's home outside the toolkit and that folder."""

import os
import pathlib
import subprocess

QB = pathlib.Path(__file__).resolve().parents[1]
PYTHON = QB / "venv" / "bin" / "python"
MAX_OUTPUT = 20_000
TIMEOUT_SECONDS = 240

PROFILE = """(version 1)
(allow default)
(deny network*)
(deny file-write*)
(allow file-write* (subpath "{work}") (literal "/dev/null") (literal "/dev/dtracehelper"))
(deny file-read* (subpath "/Users") (subpath "/Volumes") (subpath "/private/tmp") (subpath "/tmp"))
(allow file-read* (subpath "{venv}") (subpath "{work}"))
(allow file-read-metadata (subpath "/Users") (subpath "/private/tmp") (subpath "/tmp"))
"""


def clip(text: str) -> str:
    if len(text) <= MAX_OUTPUT:
        return text
    head, tail = text[: MAX_OUTPUT * 2 // 3], text[-MAX_OUTPUT // 3 :]
    return f"{head}\n... [{len(text) - len(head) - len(tail)} characters cut] ...\n{tail}"


def run_python(work: pathlib.Path, code: str, step: int) -> dict:
    """Run one script with the run's folder as the working directory."""
    work = work.resolve()
    (work / "tmp").mkdir(exist_ok=True)
    script = work / f"_cell_{step:03d}.py"
    script.write_text(code)
    profile = work / "_sandbox.sb"
    profile.write_text(PROFILE.format(work=work, venv=(QB / "venv").resolve()))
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
            ["/usr/bin/sandbox-exec", "-f", str(profile), str(PYTHON), "-B", script.name],
            cwd=work, env=env, capture_output=True, text=True, timeout=TIMEOUT_SECONDS,
        )
        return {"exit_code": done.returncode, "stdout": clip(done.stdout), "stderr": clip(done.stderr)[-6000:]}
    except subprocess.TimeoutExpired as error:
        out = error.stdout.decode() if isinstance(error.stdout, bytes) else (error.stdout or "")
        return {"exit_code": -1, "stdout": clip(out), "stderr": f"Timed out after {TIMEOUT_SECONDS} seconds."}
