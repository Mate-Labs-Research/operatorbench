"""SHA256SUMS lists every released file, and every file matches it."""

import pytest

import release_checks as RC


def test_every_file_matches_sha256sums(root):
    if not (root / RC.SUMS).exists():
        pytest.skip("no SHA256SUMS: a staging folder, not a release")
    problems = RC.check_sums(root)
    assert not problems, "\n".join(problems[:30])


def test_the_checker_notices_changes(tmp_path):
    (tmp_path / "a.txt").write_text("one")
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "b.csv").write_text("x,y\n")
    RC.write_sums(tmp_path)
    assert RC.check_sums(tmp_path) == []
    (tmp_path / "a.txt").write_text("two")
    (tmp_path / "c.txt").write_text("new")
    (tmp_path / "data" / "b.csv").unlink()
    assert RC.check_sums(tmp_path) == ["changed: a.txt", "missing: data/b.csv", "not in SHA256SUMS: c.txt"]


def test_caches_and_local_runs_are_not_released(tmp_path):
    for rel in ("__pycache__/x.pyc", ".pytest_cache/v", "runs/m/t/trial1/result.json", "kept.md"):
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text("x")
    assert RC.released_files(tmp_path) == ["kept.md"]
