"""The isotope diagrams title their axes after the columns chosen.

Reported by Darío: choosing another column for the Sr-Nd diagram --
Sr_iso, say -- left the axis titled 87Sr/86Sr.  An axis now carries the
column's name, or the ratio written out when the column is that ratio;
and the references drawn in ratio space (the fields, the mantle array,
the ε axes, the NHRL) appear only on the ratios they belong to.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from birds.views.isotopes import axis_title, is_ratio


@pytest.mark.parametrize("column, which, expected", [
    ("87Sr/86Sr", "sr", True), ("Sr87/Sr86", "sr", True),
    ("87Sr_86Sr", "sr", True), ("Sr_iso", "sr", False),
    ("143Nd/144Nd", "nd", True), ("Nd143/Nd144", "nd", True),
    ("Nd_iso", "nd", False), ("206Pb/204Pb", "206", True),
    ("Pb_iso", "206", False), ("208Pb/204Pb", "208", True),
])
def test_a_ratio_is_known_by_its_name(column, which, expected):
    assert is_ratio(column, which) is expected


def test_an_axis_is_titled_after_its_column():
    assert axis_title("87Sr/86Sr", "sr") == "⁸⁷Sr/⁸⁶Sr"
    assert axis_title("87Sr/86Sr", "sr", initial=True) == \
        "⁸⁷Sr/⁸⁶Sr  (initial)"
    assert axis_title("Sr_iso", "sr") == "Sr_iso"


def _isotopes():
    n = 6
    return pd.DataFrame({
        "Sample_Name": [f"i{k}" for k in range(n)],
        "Group": ["A"] * 3 + ["B"] * 3,
        "87Sr/86Sr": np.linspace(0.7035, 0.7060, n),
        "143Nd/144Nd": np.linspace(0.51300, 0.51250, n),
        "Sr_iso": np.linspace(300, 600, n),
        "Nd_iso": np.linspace(10, 30, n),
        "87Rb/86Sr": np.linspace(0.05, 0.5, n),
        "147Sm/144Nd": np.linspace(0.10, 0.14, n),
        "Age": [10.0] * n,
        "206Pb/204Pb": np.linspace(18.2, 19.0, n),
        "207Pb/204Pb": np.linspace(15.5, 15.6, n),
        "208Pb/204Pb": np.linspace(38.0, 38.8, n),
        "Pb_iso": np.linspace(2, 8, n),
    })


@pytest.fixture
def view(qapp, full_df):
    from birds.main_window import BirdsMainWindow
    w = BirdsMainWindow()
    w.data.df = full_df.copy()
    w.data.isotopes_df = _isotopes()
    w.on_dataset_replaced()
    w._open_isotopes("sr_nd")
    w.stack.setCurrentWidget(w.isotopes)
    qapp.processEvents()
    return w.isotopes


def _choose(combo, column):
    combo.setCurrentIndex(combo.findData(column))


def _texts(ax):
    return {t.get_text() for t in ax.texts}


def test_the_ratios_keep_their_titles_and_references(view):
    view.update_plot()
    ax = view.canvas.figure.axes[0]
    assert ax.get_xlabel() == "⁸⁷Sr/⁸⁶Sr"
    assert ax.get_ylabel() == "¹⁴³Nd/¹⁴⁴Nd"
    assert "DM" in _texts(ax)                     # the reference fields
    assert len(ax.child_axes) == 2                # εSr and εNd


def test_another_column_titles_the_axis_and_drops_the_references(view):
    _choose(view.sr_combo, "Sr_iso")
    view.update_plot()
    ax = view.canvas.figure.axes[0]
    assert ax.get_xlabel() == "Sr_iso"
    assert ax.get_ylabel() == "¹⁴³Nd/¹⁴⁴Nd"
    assert "DM" not in _texts(ax)
    assert not ax.child_axes                      # no ε on a concentration
    low, high = ax.get_xlim()
    assert low < 300 and high > 600              # the axes follow the data


def test_both_columns_renamed(view):
    _choose(view.sr_combo, "Sr_iso")
    _choose(view.nd_combo, "Nd_iso")
    view.update_plot()
    ax = view.canvas.figure.axes[0]
    assert (ax.get_xlabel(), ax.get_ylabel()) == ("Sr_iso", "Nd_iso")


def test_lead_axes_are_titled_after_their_columns(view):
    _choose(view.diagram_combo, "pb_207")
    view.update_plot()
    ax = view.canvas.figure.axes[0]
    assert (ax.get_xlabel(), ax.get_ylabel()) == ("²⁰⁶Pb/²⁰⁴Pb",
                                                  "²⁰⁷Pb/²⁰⁴Pb")
    assert any("NHRL" in line.get_label() for line in ax.lines)
    _choose(view.pb206_combo, "Pb_iso")
    view.update_plot()
    ax = view.canvas.figure.axes[0]
    assert ax.get_xlabel() == "Pb_iso"
    assert not any("NHRL" in line.get_label() for line in ax.lines)


def test_identify_reads_the_initial_ratios_the_plot_draws(view):
    view.age_box.setChecked(True)
    view.age_source.setCurrentIndex(view.age_source.findData("single"))
    view.age_value.setValue(500.0)
    view.update_plot()
    ax = view.canvas.figure.axes[0]
    assert "initial" in ax.get_xlabel()
    df = view._active_df()
    xs, ys = view._current_plot_xy(df)
    derived = view._initials_and_eps(df)
    assert np.allclose(xs, derived["sr_i"])
    assert not np.allclose(xs, df["87Sr/86Sr"])
