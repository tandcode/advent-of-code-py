"""Run every solution against locally stored puzzle data.

Puzzle inputs, examples and expected answers are NOT committed (see README / .gitignore).
Layout, relative to $AOC_DATA (default: <repo>/data):

    <year>/<day>/input.txt        your puzzle input
    <year>/<day>/example*.txt     example snippets
    <year>/<day>/expected.json    [{"file": "example.txt", "part": 1, "expected": 3, "kwargs": {}}, ...]

Days without local data are skipped.
"""
import importlib
import json
import os
from pathlib import Path

import pytest

DATA = Path(os.environ.get("AOC_DATA", Path(__file__).resolve().parent.parent / "data"))


def _cases():
    for expected_file in sorted(DATA.glob("*/*/expected.json")):
        day_dir = expected_file.parent
        year, day = day_dir.parent.name, day_dir.name
        for c in json.loads(expected_file.read_text()):
            yield pytest.param(
                year, day, c["file"], c["part"], c["expected"], c.get("kwargs", {}),
                id=f"{year}/{day}/{c['file']}/part{c['part']}",
            )


@pytest.mark.parametrize("year,day,file,part,expected,kwargs", _cases())
def test_solution(year, day, file, part, expected, kwargs):
    module = importlib.import_module(f"adventofcode.y{year}.{day}")
    data = (DATA / year / day / file).read_text()
    assert getattr(module, f"part{part}")(data, **kwargs) == expected


def test_data_present():
    if not any(DATA.glob("*/*/expected.json")):
        pytest.skip(f"no local puzzle data in {DATA}")
