#!/usr/bin/env python3
"""Check a salted commitment to a hidden split.

    python scripts/verify_commitment.py commitments/real_store_hard_split.json
        # the root matches the listed digests (no salt needed)
    python scripts/verify_commitment.py commitments/test_split.json --salt <hex> --tasks <folder>
        # first scheme: one salt for the whole split; every revealed task matches its digest
    python scripts/verify_commitment.py commitments/real_store_routine_split.json \
        --salts salts.json --tasks <folder>
        # second scheme (from 3 December 2026): one secret 32-byte salt per task; salts.json
        # maps each revealed task id to its hex salt. A sampled audit verifies the tasks whose
        # folders are present; tasks without a folder are reported as unrevealed, not as errors.

The scheme (commitments/README.md): a file's digest is sha256(salt || its bytes). The first scheme uses one salt
per split; the second, used from 3 December 2026, uses one secret 32-byte salt per task. A task's entry holds
the digests of its question.md, its key/answer_key.json and each file of its store records ("pack"). The root is
the sha256 of the JSON of {"tasks": entries, "extras": ...} with sorted keys (Python's json.dumps(doc,
sort_keys=True)); under the first scheme the root covers the entries alone.

A revealed task folder holds question.md, key/answer_key.json, and either pack/ or a task.json whose store_zip names
the store's zip, relative to --root (default: this repository).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(salt: bytes, data: bytes) -> str:
    return hashlib.sha256(salt + data).hexdigest()


def root_of(entries: dict, extras: dict | None = None) -> str:
    """The root of a commitment. The first scheme (one salt per split) hashes the task entries alone; the second (one
    salt per task, used from 3 December 2026) hashes {"tasks": entries, "extras": extras}, where extras are plain
    SHA-256 digests of the files the split was frozen with (pre-registrations, draws, harness)."""
    doc = entries if extras is None else {"tasks": entries, "extras": extras}
    return hashlib.sha256(json.dumps(doc, sort_keys=True).encode()).hexdigest()


def task_files(folder: Path, root: Path = ROOT) -> tuple:
    """(question bytes, key bytes, {pack file name: bytes}) for one revealed task."""
    question = (folder / "question.md").read_bytes()
    key = (folder / "key" / "answer_key.json").read_bytes()
    if (folder / "pack").is_dir():
        pack = {p.name: p.read_bytes() for p in sorted((folder / "pack").iterdir()) if p.is_file()}
    else:
        task = json.loads((folder / "task.json").read_bytes())
        with zipfile.ZipFile(root / task["store_zip"]) as archive:
            pack = {Path(n).name: archive.read(n) for n in sorted(archive.namelist()) if not n.endswith("/")}
    return question, key, pack


def entry(salt: bytes, question: bytes, key: bytes, pack: dict) -> dict:
    return {"question": digest(salt, question), "key": digest(salt, key),
            "pack": {name: digest(salt, data) for name, data in sorted(pack.items())}}


def verify(commitment: dict, salts: dict | None = None, tasks: Path | None = None, root: Path = ROOT) -> tuple[list, int]:
    """(problems, revealed count): [] when the commitment holds. salts maps each revealed task id to its hex salt;
    a single-salt split passes the same salt under every task id."""
    if commitment.get("root") is None:
        return ["not frozen yet: the commitment has no root"], 0
    entries = commitment.get("tasks") or {}
    problems = [] if root_of(entries, commitment.get("extras")) == commitment["root"] else ["the root does not match the listed digests"]
    if salts is None or tasks is None:
        return problems, 0
    revealed = 0
    for task_id, listed in sorted(entries.items()):
        folder = tasks / task_id
        if not folder.is_dir():
            continue  # a sampled audit: this task's salt and files are not revealed
        salt_hex = salts.get(task_id)
        if salt_hex is None:
            problems.append(f"{task_id}: no salt given for this revealed task")
            continue
        revealed += 1
        found = entry(bytes.fromhex(salt_hex), *task_files(folder, root))
        problems += [f"{task_id}: {part} differs" for part in ("question", "key") if found[part] != listed[part]]
        for name in sorted(set(found["pack"]) | set(listed["pack"])):
            if found["pack"].get(name) != listed["pack"].get(name):
                problems.append(f"{task_id}: pack/{name} differs or is missing")
    stray = [p.name for p in sorted(tasks.iterdir()) if p.is_dir() and p.name not in entries]
    problems += [f"{name}: not a task of this commitment" for name in stray]
    return problems, revealed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("commitment", type=Path)
    parser.add_argument("--salt", help="the revealed salt, in hex (first scheme: one salt per split)")
    parser.add_argument("--salts", type=Path, help="a JSON file mapping each revealed task id to its hex salt (second scheme)")
    parser.add_argument("--tasks", type=Path, help="the folder of revealed task folders")
    parser.add_argument("--root", type=Path, default=ROOT, help="the folder store_zip paths are relative to")
    args = parser.parse_args()
    commitment = json.loads(args.commitment.read_text())
    if args.salt and args.salts:
        parser.error("give either --salt (one salt per split) or --salts (one per task), not both")
    if args.salt:
        # first scheme: apply the single salt to every task
        salts = {tid: args.salt for tid in (commitment.get("tasks") or {})}
    elif args.salts:
        salts = json.loads(args.salts.read_text())
    else:
        salts = None
    problems, revealed = verify(commitment, salts, args.tasks, args.root)
    for problem in problems:
        print(problem)
    if not problems:
        checked = f"every file of {revealed} revealed task(s) matches its digest" if args.tasks and (args.salt or args.salts) else "the root matches the listed digests"
        print(f"{args.commitment.name}: {checked} (root {commitment['root']})")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
