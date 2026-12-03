"""The preview's synthetic benchmark: every task has its question, store records and key, and every key grades itself."""

import json
import zipfile

import pytest

import release_checks as RC
from grade import grade

MATCHED = {"monthly_close", "sales_tax", "ship_speed", "new_vs_returning", "refunds_scorecard", "welcome_codes"}


@pytest.fixture(scope="module")
def preview(root) -> list:
    tasks = RC.load_preview_tasks(root)
    if not tasks:
        pytest.skip("no preview in this folder")
    return tasks


def test_the_preview_is_150_tasks_on_16_stores(preview):
    assert len(preview) == 150
    assert len({t["store"] for t in preview}) == 16
    assert all(t["split"] == "preview" for t in preview)


def test_the_matched_families_hold_the_papers_96_tasks(preview):
    matched = [t for t in preview if t["matched"]]
    assert len(matched) == 96
    assert {t["family"] for t in matched} == MATCHED
    assert all(t["matched"] == (t["family"] in MATCHED) for t in preview)


def test_every_preview_task_has_its_files(root, preview):
    folders = {p.name for p in (root / "preview" / "tasks").iterdir() if p.is_dir()}
    assert folders == {t["id"] for t in preview}
    for task in preview:
        folder = root / "preview" / "tasks" / task["id"]
        for name in ("question.md", "prompt_for_chat_apps.md", "task.json", "key/answer_key.json"):
            assert (folder / name).is_file(), f"{task['id']}: no {name}"
        assert not (folder / "SOLUTION.md").exists() and not (folder / "key" / "meta.json").exists()
        assert json.loads((folder / "task.json").read_text()) == task
        key = json.loads((folder / "key" / "answer_key.json").read_text())
        assert [f["name"] for f in key["fields"]] == [f["name"] for f in task["fields"]]


def test_every_preview_key_grades_its_own_answer(root, preview):
    for task in preview:
        key = json.loads((root / task["key"]).read_text())
        graded = grade(key, {f["name"]: f["truth"] for f in key["fields"]})
        assert graded["passed"] and graded["score"] == 1.0, task["id"]


def test_preview_stores_hold_records_and_no_keys(root, preview):
    for store_zip in sorted({t["store_zip"] for t in preview}):
        with zipfile.ZipFile(root / store_zip) as archive:
            names = archive.namelist()
        assert "README.md" in names and "orders.csv" in names, store_zip
        assert not any(n.rsplit("/", 1)[-1] in ("answer_key.json", "meta.json", "SOLUTION.md") for n in names)
