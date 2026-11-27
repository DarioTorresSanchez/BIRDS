"""Groups keep their samples, and each sheet keeps its own groups.

Requested by Darío:

1. In Edit plot, a group moved up or down left its colour and symbol
   behind: a renamed group was bound to its samples by position, so
   moving it handed its look to the samples of the group that took its
   place.  A group now carries the value it stands for (its key).
2. The Data, Isotopes and Petrography sheets each have their own groups
   in Edit plot, so changing the isotopes' groups leaves the rest alone.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

from birds.diagrams.templates.base import bind_groups, get_groups
from birds.plot_style import GroupStyle, PlotStyle


# ---------------------------------------------------------------------------
# 1. A group's key
# ---------------------------------------------------------------------------

def _g(name, key=None):
    return GroupStyle(name=name, key=key)


def test_groups_bind_by_key_then_name_then_position():
    labels = ["A", "B", "C"]
    groups = [_g("Renamed C", key="C"), _g("B"), _g("Anything")]
    assert bind_groups(labels, groups) == {0: "C", 1: "B", 2: "A"}


def test_a_style_from_before_the_key_draws_as_it_did():
    labels = ["A", "B"]
    assert bind_groups(labels, [_g("First"), _g("B")]) == {0: "A", 1: "B"}


def _df():
    return pd.DataFrame({"Group": ["A", "A", "B", "B", "C"],
                         "SiO2": [50, 51, 60, 61, 70]})


def _bound(style, df):
    return {gs.name: (sorted(sub["SiO2"]), gs.color)
            for _label, sub, gs in get_groups(df, style)}


def test_a_renamed_group_moved_keeps_its_samples_and_look(qapp):
    from birds.dialogs.edit_plot_dialog import EditPlotDialog
    df = _df()
    style = PlotStyle(group_columns=["Group"], groups=[
        GroupStyle("A", color="#111111"), GroupStyle("B", color="#222222"),
        GroupStyle("C", color="#333333")])
    dialog = EditPlotDialog(style, df)
    rows = dialog._group_rows
    rows[0].name_edit.setText("Basalts")          # renamed …
    dialog._move_row(rows[0], +1)                 # … and moved twice
    dialog._move_row(dialog._group_rows[1], +1)
    moved = dialog.updated_style()
    assert [g.name for g in moved.groups] == ["B", "C", "Basalts"]
    bound = _bound(moved, df)
    assert bound["Basalts"] == ([50, 51], "#111111")
    assert bound["B"] == ([60, 61], "#222222")
    assert bound["C"] == ([70], "#333333")


def test_a_style_saved_before_keys_gets_them_from_how_it_draws(qapp):
    """A renamed group in an old session: the dialog keys it to the
    samples it was drawn on, then it can be moved safely."""
    from birds.dialogs.edit_plot_dialog import EditPlotDialog
    df = _df()
    style = PlotStyle(group_columns=["Group"], groups=[
        GroupStyle("Old name", color="#111111"),
        GroupStyle("B", color="#222222"), GroupStyle("C", color="#333333")])
    before = _bound(style, df)["Old name"]
    dialog = EditPlotDialog(style, df)
    dialog._move_row(dialog._group_rows[0], +1)
    after = dialog.updated_style()
    assert after.groups[1].key == "A"
    assert _bound(after, df)["Old name"] == before


def test_the_key_travels_in_the_session():
    style = PlotStyle(groups=[GroupStyle("Basalts", key="A")])
    back = PlotStyle.from_dict(style.to_dict())
    assert back.groups[0].key == "A"
    copied = PlotStyle()
    copied.copy_from(back)
    assert copied.groups[0].key == "A"
    old = PlotStyle.from_dict({"groups": [{"name": "Basalts"}]})
    assert old.groups[0].key is None


# ---------------------------------------------------------------------------
# 2. One style per sheet
# ---------------------------------------------------------------------------

def _isotopes():
    return pd.DataFrame({"Sample_Name": ["i1", "i2", "i3"],
                         "Group": ["Crust", "Mantle", "Mantle"],
                         "87Sr/86Sr": [0.710, 0.703, 0.704],
                         "143Nd/144Nd": [0.5120, 0.5130, 0.5129]})


@pytest.fixture
def window(qapp, full_df):
    from birds.main_window import BirdsMainWindow
    w = BirdsMainWindow()
    w.data.df = full_df.copy()
    w.data.isotopes_df = _isotopes()
    w.data.petrography_df = _isotopes().rename(columns={
        "87Sr/86Sr": "Q_mode", "143Nd/144Nd": "A_mode"})
    w.style.group_columns = ["Group"]
    w.style.groups = [GroupStyle("A"), GroupStyle("B", color="#d62728")]
    w.on_dataset_replaced()
    return w


def test_edit_plot_has_a_tab_per_sheet(qapp, full_df):
    from birds.dialogs.edit_plot_dialog import EditPlotDialog
    iso_style = PlotStyle(group_columns=["Group"])
    dialog = EditPlotDialog(PlotStyle(group_columns=["Group"]), full_df,
                            sheets=[("isotopes", "Isotopes", iso_style,
                                     _isotopes())])
    assert dialog.tabs.count() == 2
    assert set(dialog.updated_styles()) == {"data", "isotopes"}
    # the Data page's controls, on the dialog as before
    assert dialog.n_groups_spin is dialog.pages["data"].n_groups_spin
    iso_names = {g.name for g in dialog.updated_styles()["isotopes"].groups}
    assert iso_names == {"Crust", "Mantle"}


def test_a_sheet_without_its_own_style_follows_the_data_one(window):
    assert window.sheet_styles["isotopes"] is None
    assert window.isotopes.plot_style is window.style


def _accept_with(window, monkeypatch, change):
    from birds.dialogs import edit_plot_dialog

    def run(dialog):
        change(dialog)
        return edit_plot_dialog.EditPlotDialog.DialogCode.Accepted
    monkeypatch.setattr(edit_plot_dialog.EditPlotDialog, "exec", run)
    window.on_edit_plot()


def test_the_isotope_groups_change_without_touching_the_rest(window,
                                                             monkeypatch):
    def look(style):
        return (style.group_columns,
                [(g.name, g.color, g.marker) for g in style.groups])
    data_before = look(window.style)

    def recolour(dialog):
        page = dialog.pages["isotopes"]
        page._group_rows[0].color_btn.set_color("#abcdef")
    _accept_with(window, monkeypatch, recolour)
    own = window.sheet_styles["isotopes"]
    assert own is not None
    assert window.isotopes.plot_style is own
    assert own.groups[0].color == "#abcdef"
    assert look(window.style) == data_before
    assert all(g.color != "#abcdef" for g in window.style.groups)


def test_an_untouched_sheet_tab_keeps_following_the_data(window,
                                                         monkeypatch):
    def recolour_data(dialog):
        dialog.pages["data"]._group_rows[0].color_btn.set_color("#123456")
    _accept_with(window, monkeypatch, recolour_data)
    assert window.sheet_styles["isotopes"] is None
    assert window.isotopes.plot_style is window.style
    assert window.style.groups[0].color == "#123456"


def test_without_the_sheet_the_view_draws_the_data_with_its_style(window):
    window.sheet_styles["isotopes"] = PlotStyle()
    window._push_sheet_styles()
    window.data.isotopes_df = None
    assert window.isotopes.plot_style is window.style


def test_the_grouping_boxes_list_the_sheets_own_groups(window, monkeypatch):
    from birds.views.widgets import GroupingGroup
    _accept_with(window, monkeypatch, lambda d: None)

    def rename(dialog):
        page = dialog.pages["petrography"]
        page._group_rows[0].name_edit.setText("Crustal")
    _accept_with(window, monkeypatch, rename)
    box = window.petrography.findChildren(GroupingGroup)
    names = [c.text() for gg in box for c in gg._group_checks]
    assert "Crustal" in names


def test_sheet_styles_travel_in_the_session(window, tmp_path, monkeypatch):
    def recolour(dialog):
        dialog.pages["isotopes"]._group_rows[0].color_btn.set_color(
            "#abcdef")
    _accept_with(window, monkeypatch, recolour)
    from birds.session import load_session, save_session
    path = Path(tmp_path) / "s.birds"
    save_session(path, window._collect_session())
    state = load_session(path)
    assert state.sheet_styles["isotopes"]["groups"][0]["color"] == "#abcdef"

    from birds.main_window import BirdsMainWindow
    other = BirdsMainWindow()
    other._apply_session(state)
    assert other.isotopes.plot_style.groups[0].color == "#abcdef"
    assert other.sheet_styles["petrography"] is None


def test_a_session_from_before_sheet_styles_opens_as_it_was(window,
                                                            tmp_path):
    from birds.session import load_session, save_session
    path = Path(tmp_path) / "old.birds"
    state = window._collect_session()
    state.sheet_styles = {}
    save_session(path, state)
    from birds.main_window import BirdsMainWindow
    other = BirdsMainWindow()
    other._apply_session(load_session(path))
    assert other.sheet_styles == {"isotopes": None, "petrography": None}
    assert other.isotopes.plot_style is other.style
