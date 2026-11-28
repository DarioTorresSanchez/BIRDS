"""Axis limits, in-plot text size and lines typed by coordinates.

Requested by Darío: the size of the text a diagram carries, the X and Y
limits of every plot, and an annotation line placed at exact
coordinates.  These tests hold the three to what the panel promises:
the limits land where typed and leave a reversed or logarithmic axis
sound, the samples they leave out are flagged and counted, the text
keeps its proportions, a triangle takes neither limits nor X-Y
coordinates but its own, and all of it survives a session.
"""

from __future__ import annotations

import math

import numpy as np
import pandas as pd
import pytest
from matplotlib.figure import Figure

from birds import coordinates, plot_frame
from birds.annotations import ArrowAnnotation, LineAnnotation
from birds.plot_frame import FrameSettings


# ---------------------------------------------------------------------------
# Coordinates
# ---------------------------------------------------------------------------

def test_mathtext_reads_plain():
    assert coordinates.plain("Na$_2$O + K$_2$O (wt.%)") == "Na2O + K2O (wt.%)"
    assert coordinates.plain(r"$\varepsilon$Nd") == "εNd"
    assert coordinates.plain("Blocks and bombs\n> 64 mm") == \
        "Blocks and bombs > 64 mm"


def test_a_ternary_point_lands_where_the_samples_do():
    from birds.diagrams.templates.base import ternary_to_xy
    frame = coordinates.ternary(("A", "F", "M"))
    x, y = frame.to_xy([20, 30, 50])
    ex, ey = ternary_to_xy(pd.Series([20.0]), pd.Series([30.0]),
                           pd.Series([50.0]))
    assert (x, y) == pytest.approx((ex.iloc[0], ey.iloc[0]))
    # proportions or percentages: the same point
    assert frame.to_xy([0.2, 0.3, 0.5]) == pytest.approx((x, y))


def test_a_qapf_point_lands_where_the_samples_do():
    from birds.diagrams.registry import get_diagram
    diagram = get_diagram("streckeisen_qapf_plutonic")
    modes = pd.DataFrame({"Q_mode": [30.0, 0.0], "A_mode": [30.0, 40.0],
                          "P_mode": [40.0, 40.0], "F_mode": [0.0, 20.0]})
    xs, ys = diagram._compute_xy(modes)
    frame = coordinates.qapf()
    assert frame.to_xy([30, 30, 40, 0]) == pytest.approx(
        (xs.iloc[0], ys.iloc[0]))
    assert frame.to_xy([0, 40, 40, 20]) == pytest.approx(
        (xs.iloc[1], ys.iloc[1]))


@pytest.mark.parametrize("frame, values, words", [
    (coordinates.ternary("ABC"), [-1, 50, 51], "negative"),
    (coordinates.ternary("ABC"), [0, 0, 0], "nothing"),
    (coordinates.qapf(), [10, 40, 40, 10], "both quartz"),
])
def test_an_impossible_composition_is_refused(frame, values, words):
    with pytest.raises(ValueError, match=words):
        frame.to_xy(values)


# ---------------------------------------------------------------------------
# Limits and text on a bare figure
# ---------------------------------------------------------------------------

def _figure(*, log_y=False, reverse_x=False):
    fig = Figure()
    ax = fig.add_subplot(111)
    ax.scatter([1, 5, 9], [2, 4, 80], label="Group")
    ax.set_xlim(0, 10)
    ax.set_ylim(1, 100)
    if reverse_x:
        ax.invert_xaxis()
    if log_y:
        ax.set_yscale("log")
    ax.text(2, 3, "field", fontsize=7.5)
    ax.text(4, 3, "field two", fontsize=7.5)
    ax.text(6, 3, "heading", fontsize=10)
    ax.set_xlabel("X", fontsize=12)
    return fig, ax


def test_limits_land_where_typed_and_a_blank_keeps_the_diagrams():
    fig, ax = _figure()
    result = plot_frame.apply(fig, FrameSettings(x_min=2, y_max=50))
    assert ax.get_xlim() == (2, 10)
    assert ax.get_ylim() == (1, 50)
    assert result.auto_limits == ((0, 10), (1, 100))
    assert result.frame == ((2, 10), (1, 50))
    assert not result.problems


def test_a_reversed_axis_stays_reversed():
    fig, ax = _figure(reverse_x=True)
    plot_frame.apply(fig, FrameSettings(x_min=3, x_max=7))
    assert ax.get_xlim() == (7, 3)


@pytest.mark.parametrize("settings, words", [
    (FrameSettings(x_min=8, x_max=2), "minimum must be below"),
    (FrameSettings(y_min=0), "logarithmic"),
])
def test_a_bound_that_cannot_be_drawn_is_reported_not_applied(settings,
                                                              words):
    fig, ax = _figure(log_y=True)
    before = (ax.get_xlim(), ax.get_ylim())
    result = plot_frame.apply(fig, settings)
    assert (ax.get_xlim(), ax.get_ylim()) == before
    assert any(words in p for p in result.problems)


def test_samples_the_new_frame_leaves_out_are_flagged_at_the_edge():
    fig, ax = _figure()
    plot_frame.apply(fig, FrameSettings(x_max=6))
    marks = [line for line in ax.lines
             if line.get_label() == plot_frame.OFFFRAME_LABEL]
    assert len(marks) == 1                 # the sample at x = 9
    assert marks[0].get_xdata()[0] == 6
    plot_frame.apply(fig, FrameSettings(x_max=10))
    assert not [line for line in ax.lines
                if line.get_label() == plot_frame.OFFFRAME_LABEL]


def test_names_the_new_frame_leaves_out_are_not_drawn_beyond_it():
    """A field name outside narrower limits used to float past the
    axes, over the tick labels and the legend."""
    fig, ax = _figure()
    note = ax.text(0.5, 0.95, "note", transform=ax.transAxes)
    plot_frame.apply(fig, FrameSettings(x_min=3, x_max=10))
    shown = {t.get_text(): t.get_visible() for t in ax.texts}
    assert shown == {"field": False, "field two": True, "heading": True,
                     "note": True}
    inside = next(t for t in ax.texts if t.get_text() == "field two")
    assert inside.get_clip_on()
    assert not note.get_clip_on()


def test_the_text_keeps_its_proportions_and_the_axes_their_font():
    fig, ax = _figure()
    result = plot_frame.apply(fig, FrameSettings(text_size=10))
    assert result.auto_text_size == 7.5
    sizes = sorted(t.get_fontsize() for t in ax.texts)
    assert sizes == pytest.approx([10, 10, 10 * 10 / 7.5])
    assert ax.xaxis.label.get_fontsize() == 12


def test_a_triangles_apex_names_follow_the_axis_font():
    from birds.diagrams.registry import get_diagram
    from birds.diagrams.templates.base import PlotOptions
    from birds.plot_style import PlotStyle
    fig = Figure()
    get_diagram("afm").plot(fig, None, PlotStyle(), PlotOptions())
    ax = fig.axes[0]
    apex = [t for t in ax.texts if t.get_gid() == plot_frame.APEX_GID]
    assert len(apex) == 3
    before = [t.get_fontsize() for t in apex]
    plot_frame.apply(fig, FrameSettings(text_size=14))
    assert [t.get_fontsize() for t in apex] == before
    frame = coordinates.frame_of(ax)
    assert frame.kind == "ternary"
    assert not (frame.x_limits or frame.y_limits)


def test_an_annotation_scales_with_the_text():
    from birds.annotations import TextAnnotation
    fig, ax = _figure()
    TextAnnotation(x=5, y=5, text="note", fontsize=10).draw(ax)
    plot_frame.apply(fig, FrameSettings(text_size=15))
    note = next(t for t in ax.texts if t.get_text() == "note")
    assert note.get_fontsize() == pytest.approx(20)


def test_a_figure_is_laid_out_again_as_its_diagram_did(qapp):
    from birds.views.plot_canvas import PlotCanvas
    canvas = PlotCanvas()
    fig = canvas.figure
    fig.add_subplot(111).plot([0, 1], [0, 1])
    fig.tight_layout(rect=(0, 0.2, 1, 1))
    calls = []
    original = type(fig).__mro__[1].tight_layout

    def spy(self, *args, **kwargs):
        calls.append(kwargs)
        return original(self, *args, **kwargs)
    try:
        type(fig).__mro__[1].tight_layout = spy
        plot_frame.apply(fig, FrameSettings(y_max=0.5))
    finally:
        type(fig).__mro__[1].tight_layout = original
    assert calls == [{"rect": (0, 0.2, 1, 1)}]


# ---------------------------------------------------------------------------
# The panel box
# ---------------------------------------------------------------------------

def test_limits_belong_to_the_diagram_they_were_typed_on(qapp):
    from birds.views.frame_group import FrameGroup
    box = FrameGroup()
    box.set_context("tas")
    box.x_min.setText("45")
    box.x_min.editingFinished.emit()
    box.set_context("afm")
    assert box.x_min.text() == ""
    assert box.settings().x_min is None
    box.set_context("tas")
    assert box.x_min.text() == "45"
    assert box.settings().x_min == 45


def test_a_comma_is_a_decimal_point_and_rubbish_is_ignored(qapp):
    from birds.views.frame_group import FrameGroup
    box = FrameGroup()
    box.y_min.setText("0,5")
    box.y_max.setText("abc")
    settings = box.settings()
    assert settings.y_min == 0.5
    assert settings.y_max is None


def test_one_step_up_from_auto_starts_at_the_size_drawn(qapp):
    from birds.views.frame_group import FrameGroup
    box = FrameGroup()
    fig, _ax = _figure()
    box.apply(fig)
    assert "7.5" in box.text_size.specialValueText()
    box.text_size.stepUp()
    assert box.text_size.value() == 8.0


def test_the_box_survives_a_session(qapp):
    from birds.views.frame_group import FrameGroup
    box = FrameGroup()
    box.set_context("tas")
    box.x_min.setText("40")
    box.y_max.setText("12")
    box.text_size.setValue(9)
    state = box.state()
    other = FrameGroup()
    other.restore(state)
    other.set_context("tas")
    assert (other.x_min.text(), other.y_max.text()) == ("40", "12")
    assert other.text_size.value() == 9
    assert other.settings().has_limits


def test_a_triangle_leaves_the_limits_off(qapp):
    from birds.views.frame_group import FrameGroup
    from birds.diagrams.registry import get_diagram
    from birds.diagrams.templates.base import PlotOptions
    from birds.plot_style import PlotStyle
    fig = Figure()
    get_diagram("afm").plot(fig, None, PlotStyle(), PlotOptions())
    box = FrameGroup()
    box.apply(fig)
    assert not box.x_min.isEnabled() and not box.y_max.isEnabled()


# ---------------------------------------------------------------------------
# The views
# ---------------------------------------------------------------------------

@pytest.fixture
def window(qapp, full_df):
    from birds.main_window import BirdsMainWindow
    w = BirdsMainWindow()
    w.data.df = full_df.copy()
    w.style.group_columns = ["Group"]
    w.on_dataset_replaced()
    return w


def _show(window, view, qapp):
    window.stack.setCurrentWidget(view)
    qapp.processEvents()


def _select(combo, key):
    index = combo.findData(key)
    assert index >= 0, key
    combo.setCurrentIndex(index)


def test_tas_takes_the_limits_and_counts_what_they_leave_out(window, qapp):
    window._open_classification_family("volcanic")
    view = window.classification
    _show(window, view, qapp)
    _select(view.diagram_combo, "tas_volcanic")
    box = view.frame_grp
    assert (box.x_min.placeholderText(), box.x_max.placeholderText()) \
        == ("35", "78")
    box.x_min.setText("50")
    box.x_max.setText("60")
    view.update_plot()
    ax = view.canvas.figure.axes[0]
    assert ax.get_xlim() == (50, 60)
    text = view.count_label.text()
    assert "off the frame" in text, text


def test_frost_gives_each_panel_its_own_limits(window, qapp):
    window._open_classification_family("plutonic")
    view = window.classification
    _show(window, view, qapp)
    _select(view.diagram_combo, "frost")
    box = view.frame_grp
    assert box.panel_combo.count() == 4
    assert not box.panel_combo.isHidden()
    box.panel_combo.setCurrentIndex(1)
    box.x_min.setText("55")
    box.x_min.editingFinished.emit()
    view.update_plot()
    axes = [ax for ax in view.canvas.figure.axes
            if coordinates.frame_of(ax) is not None]
    assert axes[1].get_xlim()[0] == 55
    assert axes[0].get_xlim()[0] != 55


def test_spider_takes_y_limits_and_lines_by_element(window, qapp):
    window._open_spider("ree")
    view = window.spider
    _show(window, view, qapp)
    ctrl = view._controls["ree"]
    view.update_plot()
    assert not ctrl.frame_grp.x_min.isEnabled()
    assert ctrl.frame_grp.y_min.isEnabled()
    ctrl.frame_grp.y_min.setText("1")
    ctrl.frame_grp.y_max.setText("1000")
    view.update_plot()
    ax = view.canvas.figure.axes[0]
    assert ax.get_ylim() == pytest.approx((1, 1000))
    frame = coordinates.frame_of(ax)
    assert frame.kind == "categorical"
    assert frame.fields[0].choices[0] == ("La", 0.0)


def test_paired_panels_keep_their_limits_by_pair(window, qapp):
    window._open_bivariate("paired")
    view = window.bivariate
    _show(window, view, qapp)
    ctrl = view._paired
    ctrl.x_list.item(0).setSelected(True)
    ctrl.y_list.item(1).setSelected(True)
    ctrl.y_list.item(2).setSelected(True)
    view.update_plot()
    box = ctrl.frame_grp
    assert box.panel_combo.count() == 2
    box.panel_combo.setCurrentIndex(1)
    box.y_min.setText("-5")
    box.y_max.setText("300")
    box.y_max.editingFinished.emit()
    view.update_plot()
    limits = {f"{pair[1]} vs {pair[0]}": ax.get_ylim()
              for ax, pair in view._paired_axes.items()}
    assert limits[box.panel_combo.itemText(1)] == (-5, 300)
    assert limits[box.panel_combo.itemText(0)] != (-5, 300)


def test_every_view_carries_the_box(window):
    for view in (window.classification, window.tectonic, window.petrography,
                 window.isotopes, window.map, window.norm):
        assert view.frame_grp is not None
    assert window.bivariate._individual.frame_grp is not None
    assert window.statistics._plots_frame is not None


def test_the_map_is_framed_before_it_is_drawn(window, qapp):
    df = window.data.df
    df["Latitude"] = np.linspace(19.0, 19.5, len(df))
    df["Longitude"] = np.linspace(-99.5, -99.0, len(df))
    window.on_dataset_replaced()
    window._open_map()
    view = window.map
    _show(window, view, qapp)
    view.update_plot()
    view.frame_grp.x_min.setText("-99.4")
    view.frame_grp.x_max.setText("-99.1")
    view.update_plot()
    ax = view.canvas.figure.axes[0]
    assert ax.get_xlim() == pytest.approx((-99.4, -99.1))
    # the placeholders still show the frame the samples asked for
    assert float(view.frame_grp.x_min.placeholderText()) < -99.4


def test_a_box_plot_takes_y_limits_only(window, qapp):
    window._open_statistics()
    view = window.statistics
    _select(view._plot_type_combo, "box")
    view._render_stat_plot()
    assert not view._plots_frame.x_min.isEnabled()
    assert view._plots_frame.y_min.isEnabled()


def test_the_limits_go_into_the_session(window, qapp):
    window._open_classification_family("volcanic")
    view = window.classification
    _show(window, view, qapp)
    _select(view.diagram_combo, "tas_volcanic")
    view.frame_grp.y_max.setText("12")
    view.frame_grp.text_size.setValue(9)
    state = view.serialize()
    from birds.main_window import BirdsMainWindow
    other = BirdsMainWindow()
    other.classification.restore(state)
    other.classification.frame_grp.set_context("tas_volcanic")
    assert other.classification.frame_grp.y_max.text() == "12"
    assert other.classification.frame_grp.text_size.value() == 9


# ---------------------------------------------------------------------------
# Line by coordinates
# ---------------------------------------------------------------------------

def _dialog(frame, qapp, targets=None):
    from birds.dialogs.line_dialog import LineDialog
    return LineDialog(targets or [("", frame)])


def _type(dialog, start, end):
    for widgets, values in zip(dialog._fields, (start, end)):
        for widget, value in zip(widgets, values):
            if hasattr(widget, "setText"):
                widget.setText(str(value))
            else:
                widget.setCurrentIndex(value)


def test_a_line_typed_on_xy_lands_exactly(qapp):
    dialog = _dialog(coordinates.cartesian("SiO2", "Na2O+K2O"), qapp)
    _type(dialog, (45, 5), ("52,5", 0))
    dialog.style_combo.setCurrentIndex(1)
    dialog._on_accept()
    line = dialog.annotation()
    assert isinstance(line, LineAnnotation)
    assert (line.x1, line.y1, line.x2, line.y2) == (45, 5, 52.5, 0)
    assert line.linestyle == "--"


def test_an_arrow_on_a_triangle_takes_proportions(qapp):
    frame = coordinates.ternary(("A", "F", "M"))
    dialog = _dialog(frame, qapp)
    dialog.arrow_radio.setChecked(True)
    dialog.label_edit.setText("trend")
    _type(dialog, (10, 80, 10), (40, 30, 30))
    dialog._on_accept()
    arrow = dialog.annotation()
    assert isinstance(arrow, ArrowAnnotation)
    assert (arrow.x1, arrow.y1) == pytest.approx(frame.to_xy([10, 80, 10]))
    assert arrow.label == "trend"


def test_a_spider_line_is_typed_by_element(qapp):
    frame = coordinates.categorical(["La", "Ce", "Nd"], "Sample / C1")
    dialog = _dialog(frame, qapp)
    _type(dialog, (0, 10), (2, 100))
    dialog._on_accept()
    line = dialog.annotation()
    assert (line.x1, line.y1, line.x2, line.y2) == (0, 10, 2, 100)


@pytest.mark.parametrize("start, end", [(("", 5), (50, 6)),
                                        ((45, 5), (45, 5))])
def test_a_line_that_cannot_be_drawn_is_refused(qapp, start, end):
    dialog = _dialog(coordinates.cartesian(), qapp)
    _type(dialog, start, end)
    dialog._on_accept()
    assert dialog.annotation() is None
    assert not dialog.error.isHidden()


def test_the_classification_view_adds_the_typed_line(window, qapp,
                                                     monkeypatch):
    from birds.dialogs import line_dialog
    window._open_classification_family("volcanic")
    view = window.classification
    _show(window, view, qapp)
    _select(view.diagram_combo, "tas_volcanic")

    def accept(self):
        _type(self, (45, 5), (55, 9))
        self._on_accept()
        return line_dialog.LineDialog.DialogCode.Accepted
    monkeypatch.setattr(line_dialog.LineDialog, "exec", accept)
    view.annotation_ctl.group.btn_coords.click()
    assert len(view.annotation_ctl.annotations) == 1
    ax = view.canvas.figure.axes[0]
    drawn = [line for line in ax.lines
             if list(line.get_xdata()) == [45, 55]]
    assert drawn


def test_paired_lines_go_to_the_panel_picked(window, qapp, monkeypatch):
    from birds.dialogs import line_dialog
    window._open_bivariate("paired")
    view = window.bivariate
    _show(window, view, qapp)
    ctrl = view._paired
    ctrl.x_list.item(0).setSelected(True)
    ctrl.y_list.item(1).setSelected(True)
    ctrl.y_list.item(2).setSelected(True)
    view.update_plot()

    def accept(self):
        self.panel_combo.setCurrentIndex(1)
        _type(self, (1, 1), (2, 2))
        self._on_accept()
        return line_dialog.LineDialog.DialogCode.Accepted
    monkeypatch.setattr(line_dialog.LineDialog, "exec", accept)
    ctrl.annotations_grp.btn_coords.click()
    assert len(view._paired_annotations) == 1
    panel, _line = view._paired_annotations[0]
    pairs = list(view._paired_axes.values())
    assert panel == pairs[1]


def test_old_arrows_still_load():
    from birds.annotations import deserialize
    old = [{"kind": "arrow", "x1": 0, "y1": 0, "x2": 1, "y2": 1,
            "label": "", "color": "#222222", "linewidth": 1.4}]
    arrow = deserialize(old)[0]
    assert arrow.linestyle == "-"
    assert math.isclose(arrow.x2, 1)


# ---------------------------------------------------------------------------
# Background and ticks
# ---------------------------------------------------------------------------

def test_a_plain_background_is_white_and_has_no_grid():
    fig, ax = _figure()
    ax.set_facecolor("#eeeeee")
    ax.grid(True, which="both")
    plot_frame.apply(fig, FrameSettings(plain=True))
    assert ax.get_facecolor()[:3] == (1.0, 1.0, 1.0)
    assert not any(line.get_visible() for line in ax.get_xgridlines())
    assert not any(line.get_visible() for line in ax.get_ygridlines())


def test_a_plain_triangle_loses_its_ten_percent_lines_not_its_frame():
    from birds.diagrams.registry import get_diagram
    from birds.diagrams.templates.base import PlotOptions
    from birds.plot_style import PlotStyle
    fig = Figure()
    get_diagram("afm").plot(fig, None, PlotStyle(), PlotOptions())
    ax = fig.axes[0]
    grid = [line for line in ax.lines
            if line.get_gid() == plot_frame.GRID_GID]
    others = [line for line in ax.lines
              if line.get_gid() != plot_frame.GRID_GID]
    assert len(grid) == 27                 # 9 lines in 3 directions
    plot_frame.apply(fig, FrameSettings(plain=True))
    assert not any(line.get_visible() for line in grid)
    assert all(line.get_visible() for line in others)


def _minor_ticks(axis):
    return len(axis.get_minorticklocs())


@pytest.mark.parametrize("which, minor, major_length", [
    ("major", False, True), ("minor", True, False), ("both", True, True)])
def test_the_ticks_asked_for(which, minor, major_length):
    fig, ax = _figure()
    fig.canvas.draw()
    plot_frame.apply(fig, FrameSettings(ticks=which))
    fig.canvas.draw()
    for axis in (ax.xaxis, ax.yaxis):
        assert (_minor_ticks(axis) > 0) is minor
        major = axis.get_major_ticks()[0].tick1line
        assert (major.get_markersize() > 0) is major_length
        # the numbers stay on the major ticks
        assert any(t.get_text() for t in axis.get_ticklabels())


def test_minor_ticks_on_a_log_axis_are_logarithmic():
    from matplotlib.ticker import LogLocator
    fig, ax = _figure(log_y=True)
    ax.yaxis.set_minor_locator(__import__(
        "matplotlib.ticker", fromlist=["NullLocator"]).NullLocator())
    plot_frame.apply(fig, FrameSettings(ticks="both"))
    assert isinstance(ax.yaxis.get_minor_locator(), LogLocator)


def test_an_axis_of_names_keeps_its_ticks(qapp):
    fig, ax = _figure()
    coordinates.attach(ax, coordinates.categorical(["La", "Ce", "Nd"]))
    before = ax.xaxis.get_minor_locator()
    plot_frame.apply(fig, FrameSettings(ticks="both"))
    assert ax.xaxis.get_minor_locator() is before
    assert ax.yaxis.get_minor_locator() is not before


def test_background_and_ticks_survive_a_session(qapp):
    from birds.views.frame_group import FrameGroup
    box = FrameGroup()
    box.plain_chk.setChecked(True)
    box.ticks_combo.setCurrentIndex(box.ticks_combo.findData("minor"))
    other = FrameGroup()
    other.restore(box.state())
    settings = other.settings()
    assert settings.plain and settings.ticks == "minor"
    # sessions saved before these options open as drawn
    old = FrameGroup()
    old.restore({"text_size": 0.0, "limits": {}})
    assert not old.settings().has_style


def test_every_panel_of_a_view_takes_the_background(window, qapp):
    window._open_tectonic("verma_2006_basic", "volcanic", "Mafic")
    view = window.tectonic
    _show(window, view, qapp)
    view.frame_grp.plain_chk.setChecked(True)
    view.frame_grp.ticks_combo.setCurrentIndex(
        view.frame_grp.ticks_combo.findData("major"))
    view.update_plot()
    axes = [ax for ax in view.canvas.figure.axes
            if coordinates.frame_of(ax) is not None]
    assert len(axes) == 5
    for ax in axes:
        assert not any(line.get_visible() for line in ax.get_xgridlines())
        assert _minor_ticks(ax.xaxis) == 0


# ---------------------------------------------------------------------------
# The axis numbers: size and notation
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("value, text", [(0.001, "0.001"), (0.5, "0.5"),
                                         (20.0, "20"), (1000.0, "1000"),
                                         (0.30000000000000004, "0.3"),
                                         (0.0, "0")])
def test_numbers_written_in_decimals(value, text):
    assert plot_frame.decimal_text(value) == text


@pytest.mark.parametrize("value, text", [(1000.0, r"$10^{3}$"),
                                         (2500.0, r"$2.5\times10^{3}$"),
                                         (0.01, r"$10^{-2}$"),
                                         (0.0, "0")])
def test_numbers_written_in_scientific_notation(value, text):
    assert plot_frame.scientific_text(value) == text


def _log_figure():
    fig = Figure()
    ax = fig.add_subplot(111)
    ax.plot([0, 1], [0.1, 1000])
    ax.set_yscale("log")
    ax.set_ylim(0.1, 1000)
    return fig, ax


def _labels(fig, axis):
    fig.canvas.draw()
    return [t.get_text() for t in axis.get_ticklabels() if t.get_text()]


def test_a_log_axis_in_decimals(qapp):
    fig, ax = _log_figure()
    plot_frame.apply(fig, FrameSettings(notation="decimal"))
    labels = _labels(fig, ax.yaxis)
    assert {"0.1", "1", "10", "100", "1000"} <= set(labels)
    assert not any("$" in t for t in labels)


def test_a_log_axis_in_scientific_notation(qapp):
    fig, ax = _log_figure()
    plot_frame.apply(fig, FrameSettings(notation="decimal"))
    plot_frame.apply(fig, FrameSettings(notation="scientific"))
    labels = _labels(fig, ax.yaxis)
    assert labels and all("10^" in t for t in labels)


def test_a_linear_axis_in_scientific_notation(qapp):
    fig = Figure()
    ax = fig.add_subplot(111)
    ax.plot([0, 4000], [0, 1])
    ax.set_xlim(0, 4000)
    plot_frame.apply(fig, FrameSettings(notation="scientific"))
    labels = _labels(fig, ax.xaxis)
    assert "0" in labels and r"$2\times10^{3}$" in labels


def test_the_numbers_size_and_names_kept_as_names(qapp):
    fig, ax = _figure()
    coordinates.attach(ax, coordinates.categorical(["La", "Ce", "Nd"]))
    ax.set_xticks([0, 1, 2], ["La", "Ce", "Nd"])
    plot_frame.apply(fig, FrameSettings(tick_size=14, notation="decimal"))
    fig.canvas.draw()
    assert [t.get_text() for t in ax.get_xticklabels()] == ["La", "Ce", "Nd"]
    assert all(t.get_fontsize() == 14 for t in ax.get_xticklabels())
    assert all(t.get_fontsize() == 14 for t in ax.get_yticklabels())


def test_the_numbers_settings_survive_a_session(qapp):
    from birds.views.frame_group import FrameGroup
    box = FrameGroup()
    box.tick_size.setValue(11)
    box.notation_combo.setCurrentIndex(box.notation_combo.findData("decimal"))
    other = FrameGroup()
    other.restore(box.state())
    settings = other.settings()
    assert settings.tick_size == 11 and settings.notation == "decimal"


# ---------------------------------------------------------------------------
# The scale: linear or logarithmic
# ---------------------------------------------------------------------------

def _boundary_figure():
    """A field boundary straight in the data from (1, 1) to (100, 50),
    and samples, one at x = 0."""
    fig = Figure()
    ax = fig.add_subplot(111)
    ax.plot([1, 100], [1, 50], color="k")
    ax.scatter([0, 10, 50], [5, 10, 20], label="Group")
    ax.set_xlim(0, 110)
    ax.set_ylim(0, 60)
    return fig, ax


def test_an_axis_goes_logarithmic_and_its_zero_limit_moves(qapp):
    fig, ax = _boundary_figure()
    result = plot_frame.apply(fig, FrameSettings(x_scale="log"))
    assert ax.get_xscale() == "log"
    assert ax.get_yscale() == "linear"
    low, high = ax.get_xlim()
    assert 0 < low < 1 and high == 110
    # the placeholders show the frame on the new scale
    assert result.auto_limits[0][0] == pytest.approx(low)


def test_a_boundary_keeps_its_true_course_on_the_new_scale(qapp):
    import numpy as np
    fig, ax = _boundary_figure()
    plot_frame.apply(fig, FrameSettings(x_scale="log"))
    xs, ys = (np.asarray(v, dtype=float) for v in ax.lines[0].get_data())
    assert len(xs) > 2                      # redrawn through many points
    # every point still on the straight line of the data
    assert np.allclose(ys, 1 + (xs - 1) * 49 / 99)


def test_markers_stay_where_they_were(qapp):
    fig = Figure()
    ax = fig.add_subplot(111)
    line, = ax.plot([1, 2, 3], [10, 100, 1000], marker="o")
    plot_frame.apply(fig, FrameSettings(y_scale="log"))
    marks = line.get_markevery()
    xs = line.get_xdata()
    assert [xs[i] for i in marks] == [1, 2, 3]


def test_a_sample_at_zero_falls_off_a_logarithmic_frame(qapp):
    fig, ax = _boundary_figure()
    result = plot_frame.apply(fig, FrameSettings(x_scale="log"))
    marks = [line for line in ax.lines
             if line.get_label() == plot_frame.OFFFRAME_LABEL]
    assert len(marks) == 1
    assert result.frame[0][0] > 0           # the tally reads this frame


def test_a_log_diagram_goes_linear(qapp):
    from birds.diagrams.registry import get_diagram
    from birds.diagrams.templates.base import PlotOptions
    from birds.plot_style import PlotStyle
    fig = Figure()
    diagram = get_diagram("pearce2008_thyb_nbyb")
    diagram.plot(fig, None, PlotStyle(), PlotOptions())
    ax = fig.axes[0]
    assert ax.get_xscale() == "log"
    plot_frame.apply(fig, FrameSettings(x_scale="linear",
                                        y_scale="linear"))
    assert (ax.get_xscale(), ax.get_yscale()) == ("linear", "linear")


def test_a_triangle_has_no_scale_to_change(qapp):
    from birds.diagrams.registry import get_diagram
    from birds.diagrams.templates.base import PlotOptions
    from birds.plot_style import PlotStyle
    from birds.views.frame_group import FrameGroup
    fig = Figure()
    get_diagram("afm").plot(fig, None, PlotStyle(), PlotOptions())
    plot_frame.apply(fig, FrameSettings(x_scale="log", y_scale="log"))
    assert fig.axes[0].get_xscale() == "linear"
    box = FrameGroup()
    box.apply(fig)
    assert not box.x_scale.isEnabled() and not box.y_scale.isEnabled()


def test_the_scale_belongs_to_its_diagram_and_its_session(qapp):
    from birds.views.frame_group import FrameGroup
    box = FrameGroup()
    box.set_context("tas")
    box.y_scale.setCurrentIndex(box.y_scale.findData("log"))
    box.set_context("afm")
    assert box.settings().y_scale == "auto"
    box.set_context("tas")
    assert box.settings().y_scale == "log"
    other = FrameGroup()
    other.restore(box.state())
    other.set_context("tas")
    assert other.settings().y_scale == "log"


def test_views_with_log_boxes_of_their_own_hide_the_scale(window):
    assert window.bivariate._individual.frame_grp.scale_row.isHidden()
    assert window.map.frame_grp.scale_row.isHidden()
    assert not window.classification.frame_grp.scale_row.isHidden()


def test_tas_on_a_log_y_counts_what_the_scale_leaves_out(window, qapp):
    window._open_classification_family("volcanic")
    view = window.classification
    _show(window, view, qapp)
    _select(view.diagram_combo, "tas_volcanic")
    view.frame_grp.y_scale.setCurrentIndex(
        view.frame_grp.y_scale.findData("log"))
    view.update_plot()
    ax = view.canvas.figure.axes[0]
    assert ax.get_yscale() == "log"
    assert ax.get_ylim()[0] > 0


def test_a_log_log_boundary_stays_a_power_law_on_linear_axes(qapp):
    """Pearce's array is straight on log-log axes; on linear ones it is
    a curve -- not the straight chord between its ends."""
    import numpy as np
    fig = Figure()
    ax = fig.add_subplot(111)
    ax.plot([1, 100], [0.1, 10], color="k")       # y = 0.1 x
    ax.plot([1, 100], [1, 10], color="k")         # y = x ** 0.5
    ax.set_xscale("log")
    ax.set_yscale("log")
    plot_frame.apply(fig, FrameSettings(x_scale="linear",
                                        y_scale="linear"))
    xs, ys = (np.asarray(v, dtype=float) for v in ax.lines[1].get_data())
    assert len(xs) > 2
    assert np.allclose(ys, np.sqrt(xs))           # the power law, kept


def test_an_axis_with_a_second_scale_keeps_its_own(qapp):
    fig = Figure()
    ax = fig.add_subplot(111)
    ax.plot([0.702, 0.708], [0.5122, 0.5132])
    ax.secondary_xaxis("top", functions=(lambda x: (x / 0.7045 - 1) * 1e4,
                                         lambda e: 0.7045 * (1 + e / 1e4)))
    result = plot_frame.apply(fig, FrameSettings(x_scale="log",
                                                 y_scale="log"))
    assert ax.get_xscale() == "linear"            # εSr rides on it
    assert ax.get_yscale() == "log"
    assert (result.x_scale, result.y_scale) == (False, True)
