"""Dev keys match their solution notes and grade their own answers, and the hidden test split carries no key."""

import json
import re

import pytest

import release_checks as RC
from grade import grade

KEY = {"fields": [
    {"name": "orders", "type": "int", "truth": 491},
    {"name": "gross_sales", "type": "money", "truth": 115586.97, "also_accept": [116404.87]},
    {"name": "reason", "type": "string", "truth": "Lost in transit (carrier)"},
    {"name": "skus", "type": "set", "truth": ["A-1", "B-2"]},
], "readings": [{"name": "lenient", "fields": {"orders": 495, "gross_sales": 116000.0}}]}
NOTE = """# Solution note: d101_monthly_close

## Answer

- `orders`: 491
- `gross_sales`: 115586.97 (also accepted: [116404.87])
- `reason`: Lost in transit (carrier)
- `skus`: ['A-1', 'B-2']

Also accepted, as a whole (second defensible reading 'lenient'): `orders` = 495, `gross_sales` = 116000.0

## What moves the answer

- **typed_payment** moves `orders` from 491 (true) to 495 (if believed)
"""


def test_every_dev_key_matches_its_solution_note(root, dev_tasks):
    if not dev_tasks:
        pytest.skip("no dev split in this folder")
    problems = RC.check_notes(root)
    assert not problems, "\n".join(problems[:30])


def test_every_dev_task_has_its_files(root, dev_tasks):
    if not dev_tasks:
        pytest.skip("no dev split in this folder")
    listed = {t["id"] for t in dev_tasks}
    folders = {p.name for p in (root / "dev" / "tasks").iterdir() if p.is_dir()}
    assert listed == folders
    for task in dev_tasks:
        folder = root / "dev" / "tasks" / task["id"]
        for name in ("question.md", "prompt_for_chat_apps.md", "task.json", "SOLUTION.md", "key/answer_key.json", "key/meta.json"):
            assert (folder / name).is_file(), f"{task['id']}: no {name}"
        assert (root / task["store_zip"]).is_file(), f"{task['id']}: no {task['store_zip']}"
        key = json.loads((folder / "key" / "answer_key.json").read_text())
        assert [f["name"] for f in key["fields"]] == [f["name"] for f in task["fields"]]


def test_every_dev_key_grades_its_own_answer_and_each_reading_as_itself(root, dev_tasks):
    if not dev_tasks:
        pytest.skip("no dev split in this folder")
    for task in dev_tasks:
        key = json.loads((root / task["key"]).read_text())
        truth = {f["name"]: f["truth"] for f in key["fields"]}
        graded = grade(key, truth)
        assert graded["passed"] and graded["score"] == 1.0 and "reading" not in graded, task["id"]
        for reading in key.get("readings") or []:
            graded = grade(key, {**truth, **reading["fields"]})
            assert graded["passed"] and graded["reading"] == reading["name"], (task["id"], reading["name"])


def test_the_release_holds_dev_tasks_only(root, tasks):
    assert all(t.get("split") == "dev" for t in tasks), "the hidden test and real-store splits never ship"
    assert not (root / "test").exists()
    public = re.compile(r"dev/tasks/[^/]+/(SOLUTION\.md|key/(answer_key|meta)\.json)"
                       r"|sample/tasks/[^/]+/(SOLUTION\.md|key/(answer_key|meta)\.json)"
                       r"|preview/tasks/[^/]+/key/answer_key\.json")
    stray = [rel for rel in RC.released_files(root)
             if rel.rsplit("/", 1)[-1] in ("answer_key.json", "SOLUTION.md", "meta.json") and not public.fullmatch(rel)]
    assert not stray, stray[:5]


def test_the_note_checker_accepts_a_matching_note(root):
    assert RC.check_note(KEY, NOTE, root) == []


def test_the_note_checker_catches_every_kind_of_drift(root):
    wrong = json.loads(json.dumps(KEY))
    wrong["fields"][0]["truth"] = 490
    assert any("orders" in p for p in RC.check_note(wrong, NOTE, root))
    no_also = json.loads(json.dumps(KEY))
    del no_also["fields"][1]["also_accept"]
    assert any("gross_sales" in p for p in RC.check_note(no_also, NOTE, root))
    extra = json.loads(json.dumps(KEY))
    extra["fields"].append({"name": "refunds", "type": "money", "truth": 1.0})
    assert any("refunds" in p for p in RC.check_note(extra, NOTE, root))
    fewer = json.loads(json.dumps(KEY))
    fewer["fields"].pop()
    assert any("skus" in p for p in RC.check_note(fewer, NOTE, root))
    assert RC.check_note(KEY, NOTE.replace("## Answer", "## Answers"), root)[0] == "the note has no answer section"


def test_the_note_checker_compares_joint_readings(root):
    assert RC.note_readings(NOTE) == {"lenient": {"orders": "495", "gross_sales": "116000.0"}}
    unlisted = json.loads(json.dumps(KEY))
    del unlisted["readings"]
    assert any("lenient" in p and "not in the key" in p for p in RC.check_note(unlisted, NOTE, root))
    moved = json.loads(json.dumps(KEY))
    moved["readings"][0]["fields"]["orders"] = 496
    assert any("lenient" in p for p in RC.check_note(moved, NOTE, root))
    silent = NOTE.replace("Also accepted, as a whole (second defensible reading 'lenient'): `orders` = 495, "
                          "`gross_sales` = 116000.0\n", "")
    assert any("in the key, not in the note" in p for p in RC.check_note(KEY, silent, root))
