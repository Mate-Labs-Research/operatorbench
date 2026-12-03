import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
for folder in ("harness", "scripts"):
    sys.path.insert(0, str(ROOT / folder))

import release_checks  # noqa: E402


@pytest.fixture(scope="session")
def root() -> Path:
    return ROOT


@pytest.fixture(scope="session")
def tasks() -> list:
    return release_checks.load_tasks(ROOT)


@pytest.fixture(scope="session")
def dev_tasks(tasks) -> list:
    return [t for t in tasks if t.get("split") == "dev"]
