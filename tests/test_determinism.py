"""The generator rebuilds the synthetic stores byte for byte from their seeds."""

import pytest

import release_checks as RC

FALLBACK_SEED = 1019  # the smallest dev store, for a folder with no dev split yet


def test_the_generator_is_deterministic(root, dev_tasks, tmp_path):
    if dev_tasks:
        pytest.skip("a release: the next test rebuilds a released store, which also shows determinism")
    seed = FALLBACK_SEED
    RC.generate([seed], tmp_path / "first", root, hashseed="0")
    RC.generate([seed], tmp_path / "second", root, hashseed="4242")
    first, second = RC.generated_digests(tmp_path / "first"), RC.generated_digests(tmp_path / "second")
    assert any(name.startswith("dev/stores/") for name in first), "the generator wrote no store records"
    assert any(name.endswith("answer_key.json") for name in first), "the generator wrote no answer keys"
    assert first == second


def test_the_released_dev_split_matches_the_generator(root, dev_tasks):
    if not dev_tasks:
        pytest.skip("no dev split in this folder")
    seed = RC.smallest_dev_world(root)
    problems, _ = RC.compare_worlds([seed], root)
    assert not problems, "\n".join(problems[:30])
