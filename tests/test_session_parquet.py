"""Sessions keep their tables as Parquet, and every install can read them.

pyarrow, which writes and reads Parquet, was not a declared dependency.
The Mac had it, so its app saved sessions as Parquet; the Windows and
Linux installers, built from the declared dependencies, did not, and a
session saved on the Mac failed to open there with "'utf-8' codec can't
decode byte..." -- the Parquet read as CSV.  pyarrow is a dependency now,
the self-test fails a build that cannot write Parquet, and a session an
install cannot read says why.
"""

from __future__ import annotations

import contextlib
import io
import re
import sys
import zipfile
from pathlib import Path

import pandas as pd
import pytest

from birds.session import SessionError, SessionState, load_session, save_session

ROOT = Path(__file__).resolve().parents[1]

DF = pd.DataFrame({"Sample_Name": ["Darío-1", "B"], "SiO2": [50.1, 61.2],
                   "Group": ["Basalto", "Andesita"]})


@contextlib.contextmanager
def _without_pyarrow():
    """As an install without pyarrow.  Hiding the module is not enough:
    pandas 3 settles at import, finding pyarrow, to keep text in pyarrow
    arrays, and from pandas 3.1 read_csv then imports pyarrow to join
    its chunks.  Without pyarrow, pandas keeps text in Python objects."""
    with pytest.MonkeyPatch.context() as patch, \
            pd.option_context("mode.string_storage", "python"):
        for name in [m for m in sys.modules if m == "pyarrow"
                     or m.startswith("pyarrow.")]:
            patch.delitem(sys.modules, name)
        patch.setitem(sys.modules, "pyarrow", None)
        yield


@pytest.mark.parametrize("path", ["pyproject.toml", "requirements.txt"])
def test_pyarrow_is_a_declared_dependency(path):
    assert re.search(r'^\s*"?pyarrow>=', (ROOT / path).read_text(
        encoding="utf-8"), re.MULTILINE)


def test_a_session_keeps_its_tables_as_parquet(tmp_path):
    path = tmp_path / "s.birds"
    save_session(path, SessionState(data={"main": DF}))
    assert "data/main.parquet" in zipfile.ZipFile(path).namelist()
    back = load_session(path).data["main"]
    assert back["Sample_Name"].tolist() == DF["Sample_Name"].tolist()


def test_without_pyarrow_a_parquet_session_says_why(tmp_path):
    path = tmp_path / "from_the_mac.birds"
    save_session(path, SessionState(data={"main": DF}))
    with _without_pyarrow(), pytest.raises(SessionError, match="pyarrow"):
        load_session(path)


def test_csv_tables_open_without_pyarrow(tmp_path):
    """Sessions the pyarrow-less installers saved hold CSV, under a .csv
    name; some old ones under the .parquet name.  Both still open."""
    path = tmp_path / "s.birds"
    save_session(path, SessionState(data={"main": DF}))
    csv = io.BytesIO()
    DF.to_csv(csv, index=True)
    for arcname in ("data/main.csv", "data/main.parquet"):
        rewritten = tmp_path / f"{arcname.replace('/', '_')}.birds"
        with zipfile.ZipFile(path) as src, \
                zipfile.ZipFile(rewritten, "w") as dst:
            for item in src.namelist():
                if item == "data/main.parquet":
                    dst.writestr(arcname, csv.getvalue())
                else:
                    dst.writestr(item, src.read(item))
        with _without_pyarrow():
            back = load_session(rewritten).data["main"]
        assert back["SiO2"].tolist() == [50.1, 61.2], arcname
        assert back["Group"].tolist() == ["Basalto", "Andesita"], arcname


def test_the_self_test_fails_a_build_without_parquet(monkeypatch):
    from birds import selftest

    def no_engine(*_args, **_kwargs):
        raise ImportError("Unable to find a usable engine")
    monkeypatch.setattr(pd.DataFrame, "to_parquet", no_engine)
    with pytest.raises(ValueError, match="Parquet"):
        selftest._session_and_excel()
