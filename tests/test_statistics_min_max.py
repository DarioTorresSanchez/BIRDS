"""Statistics gives the minimum and maximum of every parameter.

Requested by Darío: the minimum and maximum of every parameter --
concentrations, normalised concentrations, normative minerals, trace
ratios, anomalies.  Descriptive had them, for the columns it covered;
By group had count, mean, sd and median only; and the normalised
concentrations and the CIPW norm were not summarised at all.  Now:

* the REE normalised to the anomaly chondrite (La_N ... Lu_N, Y_N), the
  incompatible elements to the primitive mantle (Cs_PM ... Lu_PM) and
  the CIPW norm (norm_Q ...) are summarised with the rest;
* By group adds min and max;
* the Paper table can add each group's [min–max].
"""

from __future__ import annotations

import numpy as np
import pytest

from birds.cipw import compute_cipw
from birds.normalizations import MULTIELEMENT_NORMS, REE_CHONDRITES
from birds.views.statistics import (
    CHONDRITE_KIND,
    NORM_KIND,
    PRIMITIVE_MANTLE_KIND,
)

PM = MULTIELEMENT_NORMS["Primitive Mantle (McDonough & Sun 1995)"]


@pytest.fixture
def window(qapp, full_df):
    from birds.main_window import BirdsMainWindow
    w = BirdsMainWindow()
    w.data.df = full_df.copy()
    w.style.group_columns = ["Group"]
    w.on_dataset_replaced()
    w._open_statistics()
    return w


def test_every_kind_of_parameter_is_summarised(window):
    st = window.statistics
    described = set(st._descriptive.index)
    for name in ("SiO2", "La", "Mg#_FeOt", "Nb/U", "Eu/Eu*", "La_N", "Yb_N",
                 "Nb_PM", "Ti_PM", "norm_Or", "norm_Ab"):
        assert name in described, name
    kinds = st._calculated_kinds
    assert kinds["La_N"] == CHONDRITE_KIND
    assert kinds["Nb_PM"] == PRIMITIVE_MANTLE_KIND
    assert kinds["norm_Ab"] == NORM_KIND


def test_descriptive_gives_min_and_max_of_each(window):
    st = window.statistics
    frame = st._summary
    for name in ("SiO2", "La_N", "Nb_PM", "norm_Ab", "Eu/Eu*", "Nb/U"):
        assert st._descriptive.loc[name, "min"] == pytest.approx(
            frame[name].min(), abs=1e-4), name
        assert st._descriptive.loc[name, "max"] == pytest.approx(
            frame[name].max(), abs=1e-4), name


def test_by_group_gives_min_and_max(window):
    st = window.statistics
    by_group = st._by_group
    frame = st._summary
    for name in ("SiO2", "La_N", "norm_Ab"):
        for stat in ("min", "max"):
            assert (name, stat) in by_group.columns, (name, stat)
        for group in ("A", "B"):
            values = frame.loc[frame["Group"] == group, name]
            assert by_group.loc[group, (name, "min")] == pytest.approx(
                values.min(), abs=1e-4)
            assert by_group.loc[group, (name, "max")] == pytest.approx(
                values.max(), abs=1e-4)


def test_the_normalised_values_are_the_spiders(window):
    st = window.statistics
    frame = st._summary
    chondrite = st.norm_combo.currentData()
    np.testing.assert_allclose(frame["La_N"],
                               frame["La"] / REE_CHONDRITES[chondrite]["La"])
    np.testing.assert_allclose(frame["Nb_PM"], frame["Nb"] / PM["Nb"])
    # Ti from TiO2, as the multi-element spider takes it
    np.testing.assert_allclose(frame["Ti_PM"],
                               frame["TiO2"] * 5993.4 / PM["Ti"])


def test_the_chondrite_follows_the_anomaly_reference(window):
    st = window.statistics
    first = st._summary["La_N"].copy()
    st.norm_combo.setCurrentIndex(st.norm_combo.count() - 1)
    st.refresh()
    chondrite = st.norm_combo.currentData()
    np.testing.assert_allclose(
        st._summary["La_N"],
        st._summary["La"] / REE_CHONDRITES[chondrite]["La"])
    assert not np.allclose(first, st._summary["La_N"])


def test_the_norm_is_the_norm_views(window):
    st = window.statistics
    norm = compute_cipw(window.data.majors_df())
    for name in ("norm_Or", "norm_Ab", "norm_An"):
        np.testing.assert_allclose(st._summary[name], norm[name])
    # A mineral no sample carries is not listed
    for name in [c for c in norm.columns if c.startswith("norm_")
                 and norm[c].fillna(0).eq(0).all()]:
        assert name not in st._summary.columns, name


def test_the_paper_table_can_add_the_range(window):
    st = window.statistics
    items = {it.text(0): it for it in st._iter_paper_items()}
    from PySide6.QtCore import Qt
    items["SiO2"].setCheckState(0, Qt.CheckState.Checked)
    st.paper_range_chk.setChecked(False)
    assert "[" not in st._paper.loc["SiO2", "A"]
    st.paper_range_chk.setChecked(True)
    cell = st._paper.loc["SiO2", "A"]
    values = st._summary.loc[st._summary["Group"] == "A", "SiO2"]
    low, high = cell.split("[")[1].rstrip("]").split("–")
    assert float(low) == pytest.approx(values.min(), abs=0.5)
    assert float(high) == pytest.approx(values.max(), abs=0.5)
