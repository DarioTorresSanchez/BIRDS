"""By group shows every variable -- ratios and anomalies included -- and
the Paper table can leave out the ± term.

Requested by Darío.  By group had a row per group and six columns per
variable: with the ratios and anomalies some hundred and seventy
variables made a thousand columns, and those two, last in the order,
sat past the eight hundredth, out of sight.  It is now a row per
variable and group, with a choice of which variables.  The Paper table
gives each mean with or without its ± standard deviation.
"""

from __future__ import annotations

import pandas as pd
import pytest

from birds.stats_engine import (by_group_long, compute_descriptive_by_group,
                                compute_paper_table)


def _frame():
    return pd.DataFrame({"Group": ["A", "A", "A", "B", "B"],
                         "SiO2": [50.0, 52.0, 54.0, 60.0, 62.0],
                         "La/Yb": [5.0, 6.0, 7.0, None, None]})


def test_by_group_reads_a_row_per_variable_and_group():
    long = by_group_long(compute_descriptive_by_group(_frame(), ["Group"]))
    assert list(long.columns) == ["Group", "count", "mean", "std",
                                  "median", "min", "max"]
    rows = list(zip(long.index, long["Group"]))
    # a group without a value of La/Yb is left out of that variable
    assert rows == [("SiO2", "A"), ("SiO2", "B"), ("La/Yb", "A")]
    sio2_a = long[(long.index == "SiO2") & (long["Group"] == "A")].iloc[0]
    assert (sio2_a["mean"], sio2_a["min"], sio2_a["max"]) == (52, 50, 54)


def test_by_group_keeps_the_variables_asked_for():
    long = by_group_long(compute_descriptive_by_group(_frame(), ["Group"]),
                         ["La/Yb"])
    assert set(long.index) == {"La/Yb"}


@pytest.fixture
def window(qapp, full_df):
    from birds.main_window import BirdsMainWindow
    w = BirdsMainWindow()
    w.data.df = full_df.copy()
    w.style.group_columns = ["Group"]
    w.on_dataset_replaced()
    w._open_statistics()
    w.statistics.refresh()
    return w


@pytest.mark.parametrize("kind", ["Trace-element ratios", "Anomalies"])
def test_by_group_shows_the_ratios_and_anomalies(window, kind):
    st = window.statistics
    combo = st.by_group_kind_combo
    combo.setCurrentIndex(combo.findData(kind))
    shown = st.by_group_display()
    expected = {name for name, k in st._calculated_kinds.items()
                if k == kind}
    assert expected and set(shown.index) <= expected
    assert set(shown.index) == {name for name in expected
                                if name in set(shown.index)}
    assert st.by_group_table.rowCount() == len(shown)
    assert st.by_group_table.horizontalHeaderItem(1).text() == "count"


def test_by_group_with_all_variables_lists_them_all(window):
    st = window.statistics
    shown = st.by_group_display()
    names = {c[0] for c in st._by_group.columns}
    assert set(shown.index) <= names
    assert any(k == "Anomalies" for k in st._calculated_kinds.values())
    assert {n for n, k in st._calculated_kinds.items()
            if k == "Anomalies"} & set(shown.index)


def test_the_paper_table_without_the_sd():
    df = _frame()
    with_sd = compute_paper_table(df, ["Group"], ["SiO2"])
    without = compute_paper_table(df, ["Group"], ["SiO2"], show_sd=False)
    assert with_sd.loc["SiO2", "A"] == "52.0 ± 2.0"
    assert without.loc["SiO2", "A"] == "52.0"     # the same decimals
    assert "±" not in "".join(without.astype(str).values.ravel())


def test_the_paper_table_box_switches_the_sd(window):
    st = window.statistics
    st._set_paper_checks(False)
    first = next(st._iter_paper_items())
    from PySide6.QtCore import Qt
    first.setCheckState(0, Qt.CheckState.Checked)
    st._update_paper_table()
    assert "±" in "".join(st._paper.astype(str).values.ravel())
    st.paper_sd_chk.setChecked(False)
    assert "±" not in "".join(st._paper.astype(str).values.ravel())
