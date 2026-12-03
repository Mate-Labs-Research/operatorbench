"""The agent loop end to end, with a scripted model in place of an API: no network, no keys."""

import io
import json
import os
import subprocess
import sys
import time
import urllib.error
import zipfile
from pathlib import Path

import pytest

import agent
import sandbox
from grade import grade


class ScriptedModel:
    """Stands in for a provider: one run_python call, then submit_answer."""

    model = "scripted"

    def __init__(self, answer, code="import os\nprint(sorted(os.listdir('data')))"):
        self.answer, self.code, self.turns, self.outputs = answer, code, 0, []

    def start(self, system, user):
        self.system, self.user = system, user

    def turn(self):
        self.turns += 1
        if self.turns == 1:
            return {"text": "", "calls": [{"id": "1", "name": "run_python", "args": {"code": self.code}}]}
        return {"text": "", "calls": [{"id": "2", "name": "submit_answer", "args": {"answer": self.answer}}]}

    def tool_results(self, results):
        self.outputs += results

    def nudge(self, text):
        pass


@pytest.fixture(autouse=True)
def sandbox_mode(monkeypatch):
    if sys.platform != "darwin":
        monkeypatch.setenv("CB_SANDBOX", "none")  # CI: the runner is a throwaway VM


def make_pack(folder):
    folder.mkdir(parents=True)
    (folder / "orders.csv").write_text("order_id,total_price\nO1,10.00\n")
    (folder / "README.md").write_text("# About this export\n")


def test_a_task_with_a_pack_folder(tmp_path):
    task = tmp_path / "task"
    make_pack(task / "pack")
    (task / "question.md").write_text("How many orders are there?")
    model = ScriptedModel({"orders": 1})
    result = agent.run(model, task, tmp_path / "run")
    assert result["stop"] == "submitted" and result["answer"] == {"orders": 1} and result["tool_calls"] == 1
    output = model.outputs[0]["output"]
    assert output["exit_code"] == 0, output
    assert "orders.csv" in output["stdout"]
    assert "data/orders.csv" in model.user
    assert "messy" not in model.system  # the paper's neutral prompt is the default
    assert (tmp_path / "run" / "transcript.json").is_file() and (tmp_path / "run" / "result.json").is_file()
    saved = json.loads((tmp_path / "run" / "result.json").read_text())
    assert saved["system_variant"] == "neutral" and saved["max_seconds"] == 60 * 60
    assert saved["seconds_lost_to_retries"] == 0 and len(saved["system_sha256"]) == 16


def test_a_task_in_the_kit_layout_reads_its_store_zip(tmp_path):
    make_pack(tmp_path / "records")
    with zipfile.ZipFile(tmp_path / "store.zip", "w") as archive:
        for path in sorted((tmp_path / "records").iterdir()):
            archive.write(path, path.name)
    task = tmp_path / "task"
    task.mkdir()
    (task / "question.md").write_text("How many orders are there?")
    (task / "task.json").write_text(json.dumps({"store_zip": str(tmp_path / "store.zip")}))
    model = ScriptedModel({"orders": 1})
    result = agent.run(model, task, tmp_path / "run")
    assert result["stop"] == "submitted"
    assert "README.md" in model.outputs[0]["output"]["stdout"]


@pytest.mark.skipif(sys.platform != "darwin", reason="the sandbox is macOS sandbox-exec")
def test_the_sandbox_blocks_the_network_and_writes_outside_the_run(tmp_path):
    outside = tmp_path / "outside.txt"
    code = (
        "import socket\n"
        "try:\n    socket.create_connection(('192.0.2.1', 9), timeout=2)\n    print('network: open')\n"
        "except OSError as error:\n    print('network: blocked', error)\n"
        f"try:\n    open({str(outside)!r}, 'w').write('x')\n    print('write: open')\n"
        "except OSError as error:\n    print('write: blocked', error)\n"
    )
    work = tmp_path / "work"
    work.mkdir()
    output = sandbox.run_python(work, code, 1)
    assert "network: blocked" in output["stdout"], output
    assert "write: blocked" in output["stdout"], output
    assert not outside.exists()


def test_a_released_dev_task_end_to_end(root, dev_tasks, tmp_path):
    if not dev_tasks:
        pytest.skip("no dev split in this folder")
    task = min(dev_tasks, key=lambda t: (t.get("store_orders") or 0, t["id"]))
    folder = root / "dev" / "tasks" / task["id"]
    key = json.loads((folder / "key" / "answer_key.json").read_text())
    model = ScriptedModel({f["name"]: f["truth"] for f in key["fields"]})
    result = agent.run(model, folder, tmp_path / "run")
    assert result["stop"] == "submitted"
    assert "orders.csv" in model.outputs[0]["output"]["stdout"]
    assert grade(key, result["answer"])["passed"]


def test_vertex_needs_a_project_from_the_environment(monkeypatch):
    monkeypatch.delenv("CB_GCP_PROJECT", raising=False)
    monkeypatch.delenv("GOOGLE_CLOUD_PROJECT", raising=False)
    with pytest.raises(RuntimeError, match="CB_GCP_PROJECT"):
        agent.Gemini("gemini-test")
    monkeypatch.setenv("CB_GCP_PROJECT", "your-project")
    assert "/projects/your-project/" in agent.Gemini("gemini-test").url
    assert "/projects/your-project/" in agent.VertexChat("partner/model", "partner").url


def failing_once(monkeypatch, wait: float = 0.0):
    """urlopen that fails the first call with HTTP 429 (after `wait` real seconds) and then answers; no back-off sleep."""
    real_sleep, calls = time.sleep, []

    def urlopen(request, timeout=None):
        calls.append(request.full_url)
        if len(calls) == 1:
            real_sleep(wait)
            raise urllib.error.HTTPError(request.full_url, 429, "busy", {}, io.BytesIO(b"rate limited"))
        return io.BytesIO(b'{"ok": true}')

    monkeypatch.setattr(agent.urllib.request, "urlopen", urlopen)
    monkeypatch.setattr(agent.time, "sleep", lambda seconds: None)
    return calls


def test_a_provider_retry_is_counted_as_lost_time(monkeypatch):
    calls = failing_once(monkeypatch)
    before = agent.retry_seconds()
    assert agent.post_json("https://provider.invalid/v1", {}, {"x": 1}) == {"ok": True}
    assert len(calls) == 2
    assert agent.retry_seconds() - before >= 5  # the first back-off is 5 seconds


class RetryingModel(ScriptedModel):
    """Its first turn hits a busy provider: one failed call that takes `wait` seconds, then an answer."""

    def __init__(self, answer, wait):
        super().__init__(answer)
        self.wait = wait

    def turn(self):
        if self.turns == 0:
            agent.post_json("https://provider.invalid/v1", {}, {})
        return super().turn()


def test_retry_waits_do_not_count_against_the_time_limit(monkeypatch, tmp_path):
    task = tmp_path / "task"
    make_pack(task / "pack")
    (task / "question.md").write_text("How many orders are there?")
    failing_once(monkeypatch, wait=1.5)
    monkeypatch.setattr(agent, "MAX_SECONDS", 1)  # the failed call alone outlasts the limit
    result = agent.run(RetryingModel({"orders": 1}, 1.5), task, tmp_path / "run")
    assert result["stop"] == "submitted", result["stop"]
    assert result["seconds_lost_to_retries"] >= 6 and result["max_seconds"] == 1


def test_without_retries_the_time_limit_still_stops_a_run(monkeypatch, tmp_path):
    task = tmp_path / "task"
    make_pack(task / "pack")
    (task / "question.md").write_text("How many orders are there?")
    monkeypatch.setattr(agent, "MAX_SECONDS", -1)
    result = agent.run(ScriptedModel({"orders": 1}), task, tmp_path / "run")
    assert result["stop"] == "time limit" and result["seconds_lost_to_retries"] == 0


def test_a_task_can_say_who_the_analyst_works_for(tmp_path):
    task = tmp_path / "task"
    make_pack(task / "pack")
    (task / "question.md").write_text("How many orders are there?")
    (task / "system_role.txt").write_text("You are an analyst on the brand's growth team.\n")
    model = ScriptedModel({"orders": 1})
    agent.run(model, task, tmp_path / "run")
    assert model.system.startswith("You are an analyst on the brand's growth team. Work only from those files.")
    assert "leadership team" not in model.system


@pytest.mark.parametrize("value,variant", [("", "neutral"), ("neutral", "neutral"), ("hinted", "hinted")])
def test_the_system_prompt_setting(value, variant):
    harness = Path(agent.__file__).resolve().parent
    code = "import agent; print(agent.SYSTEM_VARIANT, 'messy' in agent.SYSTEM)"
    out = subprocess.run([sys.executable, "-c", code], cwd=harness, capture_output=True, text=True,
                         env={**os.environ, "CB_SYSTEM_PROMPT": value})
    assert out.returncode == 0, out.stderr
    assert out.stdout.split() == [variant, str(variant == "hinted")]


def test_an_unknown_system_prompt_setting_stops_the_harness():
    harness = Path(agent.__file__).resolve().parent
    out = subprocess.run([sys.executable, "-c", "import agent"], cwd=harness, capture_output=True, text=True,
                         env={**os.environ, "CB_SYSTEM_PROMPT": "hint"})
    assert out.returncode != 0 and "CB_SYSTEM_PROMPT" in out.stderr
