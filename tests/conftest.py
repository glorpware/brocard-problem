"""Shared fixtures: a fresh claims database in a temporary repository."""

# --- Imports --- #
import sqlite3
from collections.abc import Iterator
from pathlib import Path

import pytest

from brocard_tools.database import add_claim, connect, create_database


################################################################
@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """Return an empty repository folder."""
    return tmp_path


################################################################
@pytest.fixture
def connection(repo: Path) -> Iterator[sqlite3.Connection]:
    """Return a connection to a new database holding a small claim tree."""
    create_database(repo)
    opened = connect(repo)
    add_claim(opened, "A", "Arithmetic", 1, branch="A-arithmetic.md")
    add_claim(opened, "A1", "Consecutive factors", 1, branch="A-arithmetic.md")
    add_claim(opened, "B", "Modular methods", 1)
    yield opened
    opened.close()
