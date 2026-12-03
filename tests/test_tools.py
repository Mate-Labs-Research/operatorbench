"""The commitment tool."""

import json
import secrets

import verify_commitment as VC


def make_task(folder, answer):
    (folder / "pack").mkdir(parents=True)
    (folder / "key").mkdir()
    (folder / "question.md").write_text("How many orders?\n")
    (folder / "pack" / "orders.csv").write_text("order_id\nO1\n")
    (folder / "key" / "answer_key.json").write_text(json.dumps({"fields": [{"name": "orders", "type": "int", "truth": answer}]}))


def freeze(tasks_dir, salt):
    entries = {t.name: VC.entry(salt, *VC.task_files(t)) for t in sorted(tasks_dir.iterdir())}
    return {"root": VC.root_of(entries), "tasks": entries}


def test_a_commitment_verifies_after_the_reveal_and_catches_a_changed_key(tmp_path):
    make_task(tmp_path / "tasks" / "t_a", 3)
    make_task(tmp_path / "tasks" / "t_b", 5)
    salt = secrets.token_bytes(32)
    commitment = freeze(tmp_path / "tasks", salt)
    assert VC.verify(commitment) == ([], 0)
    salts = {t: salt.hex() for t in commitment["tasks"]}  # the first scheme: one salt for every task
    assert VC.verify(commitment, salts, tmp_path / "tasks") == ([], 2)
    (tmp_path / "tasks" / "t_b" / "key" / "answer_key.json").write_text('{"fields": []}')
    assert VC.verify(commitment, salts, tmp_path / "tasks") == (["t_b: key differs"], 2)
    wrong = {t: secrets.token_bytes(32).hex() for t in commitment["tasks"]}
    assert VC.verify(commitment, wrong, tmp_path / "tasks")[0]  # a wrong salt fails everything
    # a sampled audit: only t_a revealed, t_b's folder absent
    import shutil
    shutil.rmtree(tmp_path / "tasks" / "t_b")
    one = {t: salt.hex() for t in commitment["tasks"]}
    assert VC.verify(commitment, one, tmp_path / "tasks") == ([], 1)


def test_published_commitments_are_consistent(root):
    files = sorted((root / "commitments").glob("*.json"))
    assert files
    for path in files:
        commitment = json.loads(path.read_text())
        if commitment.get("root") is None:
            assert commitment.get("tasks") == {}, f"{path.name}: tasks listed without a root"
            continue
        assert VC.verify(commitment)[0] == [], path.name
