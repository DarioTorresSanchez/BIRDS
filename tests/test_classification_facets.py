"""One panel per group on the classification diagrams.

Requested by Darío: the Classification view's *Separate plot by group
(facet)* box went into the plot options and no template read it, so
ticking it changed nothing.  Each group now gets the whole diagram with
its own samples (birds/diagrams/facets.py).  These tests hold the
panels to that, Frost's four-panel grid included, and keep what works
on a single diagram working on the panels: the typed limits, the sample
tally, the annotations, Identify sample and the cross-view selection.
"""

from __future__ import annotations

import pandas as pd
import pytest
from matplotlib.figure import Figure

from birds.annotations import LineAnnotation, SampleAnnotation
from birds.diagrams.facets import grid_shape, plot_by_group
from birds.diagrams.registry import get_diagram
from birds.diagrams.templates.base import PlotOptions, get_groups
from birds.plot_frame import ANNOTATION_GID
from birds.plot_style import GroupStyle, PlotStyle


def _samples(ax) -> dict:
    """``{label: number of points}`` of the samples drawn on *ax*."""
    return {c.get_label(): len(c.get_offsets()) for c in ax.collections
            if not c.get_label().startswith("_")}


def _plot(key, df, style, options=None) -> tuple:
    fig = Figure(figsize=(9, 7))
    facets = plot_by_group(get_diagram(key), fig, get_groups(df, style),
                           style, options or PlotOptions())
    fig.canvas.draw()
    return fig, facets


# ---------------------------------------------------------------------------
# The panels
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n, shape", [(2, (1, 2)), (3, (2, 2)), (4, (2, 2)),
                                      (5, (2, 3)), (9, (3, 3)),
                                      (10, (3, 4))])
def test_the_panels_are_laid_out_near_a_square(n, shape):
    assert grid_shape(n) == shape


def test_each_group_gets_the_whole_diagram_with_its_samples(full_df,
                                                            plot_style):
    fig, facets = _plot("tas_volcanic", full_df, plot_style)
    assert [f.label for f in facets] == ["A", "B"]
    for facet in facets:
        assert facet.subfigure.get_suptitle() == facet.label
        (ax,) = facet.axes
        assert _samples(ax) == {facet.label: 6}
        # the fields are drawn on every panel, not on the first alone
        assert any(t.get_text() == "Basalt" for t in ax.texts)
    # One legend for the figure, none on the panels.
    assert all(ax.get_legend() is None for ax in fig.axes)
    (legend,) = fig.legends
    assert [t.get_text() for t in legend.get_texts()] == \
        ["Irvine & Baragar (1971)", "A", "B"]


def test_a_spare_cell_holds_the_legend(full_df):
    df = full_df.assign(Group=["A"] * 4 + ["B"] * 4 + ["C"] * 4)
    style = PlotStyle(group_columns=["Group"],
                      groups=[GroupStyle(name=g) for g in "ABC"])
    fig, facets = _plot("afm", df, style)
    assert len(facets) == 3
    assert not fig.legends
    spare = fig.subfigs[3]
    assert not spare.axes and len(spare.legends) == 1


def test_each_panel_keeps_its_groups_colour_and_name(full_df):
    """Group A is bound to the unnamed style by position; drawn alone
    with the full style, it would take the first free style -- B's
    blue, and B's name."""
    style = PlotStyle(group_columns=["Group"], groups=[
        GroupStyle(name="B", color="#0000ff"),
        GroupStyle(name="", color="#ff0000")])
    expected = {label: gs.color for label, _df, gs in
                get_groups(full_df, style)}
    assert expected == {"B": "#0000ff", "A": "#ff0000"}
    rgb = {"#0000ff": (0, 0, 1), "#ff0000": (1, 0, 0)}
    _fig, facets = _plot("tas_volcanic", full_df, style)
    assert sorted(f.label for f in facets) == ["A", "B"]
    for facet in facets:
        (ax,) = facet.axes
        (points,) = [c for c in ax.collections if c.get_label() == facet.label]
        assert tuple(points.get_facecolor()[0][:3]) == pytest.approx(
            rgb[expected[facet.label]])


def test_frost_draws_its_four_panels_for_every_group(full_df, plot_style):
    _fig, facets = _plot("frost", full_df, plot_style)
    for facet in facets:
        assert len(facet.axes) == 4
        drawn = [_samples(ax) for ax in facet.axes]
        assert all(set(d) <= {facet.label} for d in drawn)
        assert any(d for d in drawn)


@pytest.mark.parametrize("key", ["jensen", "barker_anaborn", "haplogranite"])
def test_the_ternaries_take_panels_too(full_df, plot_style, key):
    _fig, facets = _plot(key, full_df, plot_style)
    assert [len(f.axes) for f in facets] == [1, 1]


def test_no_legend_when_the_legend_is_off(full_df, plot_style):
    options = PlotOptions()
    options.legend.visible = False
    fig, _facets = _plot("tas_volcanic", full_df, plot_style, options)
    assert not fig.legends
    assert all(not sf.legends for sf in fig.subfigs)


# ---------------------------------------------------------------------------
# In the view
# ---------------------------------------------------------------------------

@pytest.fixture
def window(qapp, full_df):
    from birds.main_window import BirdsMainWindow
    w = BirdsMainWindow()
    w.data.df = full_df.copy()
    w.style.group_columns = ["Group"]
    w.on_dataset_replaced()
    w._open_classification_family("volcanic")
    w.stack.setCurrentWidget(w.classification)
    qapp.processEvents()
    return w


@pytest.fixture
def view(window):
    return window.classification


def _select(view, key):
    view.diagram_combo.setCurrentIndex(view.diagram_combo.findData(key))


def _groups(view):
    return get_groups(view._rock_type_filtered_df(), view.plot_style)


def test_ticking_the_box_draws_a_panel_per_group(view):
    _select(view, "tas_volcanic")
    assert len(view.canvas.figure.axes) == 1
    view.facet_chk.setChecked(True)          # redraws on its own
    groups = _groups(view)
    assert len(groups) == 2
    assert [f.label for f in view._facets] == [g[0] for g in groups]
    assert len(view.canvas.figure.axes) == 2
    view.facet_chk.setChecked(False)
    assert view._facets == []
    assert len(view.canvas.figure.axes) == 1
    # back on the template's own tight_layout
    assert view.canvas.figure._last_layout is not None


def test_one_group_is_drawn_as_one_diagram(view):
    view.plot_style.groups[1].visible = False
    view.facet_chk.setChecked(True)
    assert view._facets == []
    assert len(view.canvas.figure.axes) == 1


def test_the_tally_is_the_same_with_panels(view):
    _select(view, "tas_volcanic")
    alone = view.count_label.text()
    view.facet_chk.setChecked(True)
    assert view.count_label.text() == alone
    view.frame_grp.x_min.setText("50")
    view.update_plot()
    assert all(ax.get_xlim()[0] == 50 for ax in view.canvas.figure.axes)
    with_panels = view.count_label.text()
    assert "off the frame" in with_panels
    view.facet_chk.setChecked(False)
    assert view.count_label.text() == with_panels


def test_frost_limits_go_to_that_panel_of_every_group(window, view):
    window._open_classification_family("plutonic")
    _select(view, "frost")
    view.facet_chk.setChecked(True)
    box = view.frame_grp
    assert box.panel_combo.count() == 4
    box.panel_combo.setCurrentIndex(1)
    box.x_min.setText("55")
    box.x_min.editingFinished.emit()
    view.update_plot()
    for facet in view._facets:
        assert facet.axes[1].get_xlim()[0] == 55
        assert facet.axes[0].get_xlim()[0] != 55


def test_lines_go_on_every_panel_and_a_sample_on_its_own(view):
    _select(view, "tas_volcanic")
    view.facet_chk.setChecked(True)
    (first, second) = view._facets
    diagram = get_diagram("tas_volcanic")
    xs, ys = diagram._compute_xy(second.df)
    name = second.df["Sample_Name"].iloc[0]
    view.annotation_ctl.annotations = [
        LineAnnotation(x1=45, y1=2, x2=60, y2=12),
        SampleAnnotation(px=float(xs.iloc[0]), py=float(ys.iloc[0]),
                         dx=1, dy=1, label=name)]
    view.update_plot()
    first, second = view._facets
    for facet in (first, second):
        ax = facet.axes[0]
        assert any(list(line.get_xdata()) == [45, 60] for line in ax.lines)
    labels = {f.label: [t.get_text() for t in f.axes[0].texts
                        if t.get_gid() == ANNOTATION_GID]
              for f in (first, second)}
    assert labels == {first.label: [], second.label: [name]}


def test_identify_picks_among_the_panel_clicked(view):
    _select(view, "tas_volcanic")
    view.facet_chk.setChecked(True)
    first, second = view._facets
    xs, ys = get_diagram("tas_volcanic")._compute_xy(first.df)
    # A click right on a sample of the first group, in the second's panel
    view.annotation_ctl.clicked_axes = second.axes[0]
    _px, _py, label = view._resolve_sample(float(xs.iloc[0]),
                                           float(ys.iloc[0]))
    assert label in set(second.df["Sample_Name"])
    view.annotation_ctl.clicked_axes = first.axes[0]
    _px, _py, label = view._resolve_sample(float(xs.iloc[0]),
                                           float(ys.iloc[0]))
    assert label == first.df["Sample_Name"].iloc[0]


def test_a_selected_sample_is_ringed_on_its_groups_panel(view):
    _select(view, "tas_volcanic")
    view.facet_chk.setChecked(True)
    first, second = view._facets
    name = second.df["Sample_Name"].iloc[0]
    points = dict(view._selection_points(pd.Series([name])))
    assert points[first.axes[0]] == []
    assert len(points[second.axes[0]]) == 1


def test_the_box_is_shown_and_survives_a_session(view):
    assert not view.facet_chk.isHidden()
    view.facet_chk.setChecked(True)
    state = view.serialize()
    assert state["facet"] is True
    view.facet_chk.setChecked(False)
    view.restore(state)
    assert view.facet_chk.isChecked()
