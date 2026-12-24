"""The engine next to the sample book: what a new book starts from, without this book's data or tools/local."""

import shutil
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def sample_book(tmp_path):
    book = tmp_path / "book"
    shutil.copytree(ROOT / "tests/sample-book", book)
    shutil.copytree(ROOT / "tools", book / "tools", ignore=shutil.ignore_patterns("local", ".venv", ".cache", "__pycache__"))
    return book
