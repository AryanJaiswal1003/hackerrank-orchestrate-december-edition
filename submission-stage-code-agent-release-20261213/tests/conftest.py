import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
DATASET = ROOT / "dataset"
sys.path.insert(0, str(ROOT / "code"))


@pytest.fixture(scope="session")
def dataset_dir() -> Path:
    return DATASET
