"""The panel box for a diagram's axis limits, background, ticks and
in-plot text size.

Every plotting view carries one, just above its annotations.  The view
draws its diagram, then calls :meth:`FrameGroup.apply` on the figure;
the box applies what the user set (birds/plot_frame.py) and shows, as
the fields' grey placeholders, the limits the diagram drew on its own.

The limits belong to a diagram, as its annotations do: a view showing
several diagrams calls :meth:`FrameGroup.set_context` with the current
one's key, and limits typed on TAS are not carried to the AFM.  On a
diagram of distinct panels -- Frost's four, Verma's five, the pairs of
Bivariate *Paired* -- each panel keeps its own, picked from *Panel*.
The text size, the plain background and the ticks are the view's, for
every diagram it shows.
"""

from __future__ import annotations

import math
from typing import Dict, List, Optional, Sequence, Tuple

from PySide6.QtCore import QTimer, Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QWidget,
)

from .. import plot_frame
from ..i18n import tr
from ..plot_frame import FrameResult, FrameSettings

#: Bounds of one panel: x_min, x_max, y_min, y_max, as typed.
Bounds = Tuple[str, str, str, str]
_EMPTY: Bounds = ("", "", "", "")
#: The key of the bounds shared by every panel of a figure.
WHOLE = ""

#: An axis's scale, as (label, plot_frame code).
SCALE_CHOICES = (("Auto", "auto"),
                 ("Linear", "linear"),
                 ("Log", "log"))

#: How the axis numbers are written, as (label, plot_frame code).
NOTATION_CHOICES = (("As the diagram writes them", "auto"),
                    ("Decimal (0.1, 1, 10)", "decimal"),
                    ("Scientific (10⁻¹, 10⁰, 10¹)", "scientific"))

#: The tick choices, as (label, plot_frame code).
TICK_CHOICES = (("As the diagram draws them", "auto"),
                ("Major only", "major"),
                ("Minor only", "minor"),
                ("Major and minor", "both"))


def _number(text: str) -> Optional[float]:
    """*text* as a number -- with a decimal point or comma -- or None
    when it is empty or not a number."""
    text = (text or "").strip().replace(",", ".")
    if not text:
        return None
    try:
        value = float(text)
    except ValueError:
        return None
    return value if math.isfinite(value) else None


def _short(value: float) -> str:
    """A limit as the placeholder shows it: 4 significant figures."""
    return f"{value:.4g}"


def panels_of(figure) -> Optional[list]:
    """``[(key, label, ax)]`` for a figure of distinct panels -- a
    multi-panel template, Frost's or Verma's -- that take limits; None
    for a figure with one."""
    from ..coordinates import frame_of, plain
    axes = []
    for ax in figure.axes:
        frame = frame_of(ax)
        if frame is not None and (frame.x_limits or frame.y_limits):
            axes.append(ax)
    if len(axes) < 2:
        return None
    out = []
    for i, ax in enumerate(axes):
        title = plain(ax.get_title())
        label = (f"{i + 1}. {title}" if title
                 else tr("Panel {n}").format(n=i + 1))
        out.append((str(i), label, ax))
    return out


def panels_across(figures) -> Optional[list]:
    """:func:`panels_of` for one diagram drawn on several *figures* --
    a panel per group, as Classification draws its facets.

    ``[(key, label, [ax, …])]``: panel *k* gathers the *k*-th panel of
    every group, so limits typed on Frost's MALI apply to each group's
    MALI, and are the ones typed without facets.  None when the diagram
    has one axes, or the groups' panels differ: then the limits go to
    every axes alike.
    """
    each = [panels_of(figure) for figure in figures]
    if not each or any(p is None for p in each) \
            or len({len(p) for p in each}) != 1:
        return None
    return [(key, label, [panels[i][2] for panels in each])
            for i, (key, label, _ax) in enumerate(each[0])]


class FrameGroup(QGroupBox):
    """Text size in the plot, background, ticks and X / Y limits.

    Emits :attr:`changed`, gathered over a moment, whenever the user
    changes something; the view redraws on it.
    """

    changed = Signal()

    def __init__(self, title: str = "Axes, grid and text in the plot", *,
                 scales: bool = True) -> None:
        """*scales* off hides the Scale row, for a view that sets its
        scales itself (Bivariate and Spider have Log scale boxes; the
        map is in degrees)."""
        super().__init__(title)
        form = QFormLayout(self)
        form.setContentsMargins(8, 12, 8, 8)
        form.setSpacing(4)

        self.text_size = QDoubleSpinBox()
        self.text_size.setRange(0.0, 48.0)
        self.text_size.setSingleStep(0.5)
        self.text_size.setDecimals(1)
        self.text_size.setSuffix(" pt")
        self.text_size.setSpecialValueText(tr("Auto"))
        # Wide enough for "Auto (7.5 pt)".
        self.text_size.setMinimumWidth(130)
        self.text_size.setToolTip(
            "Size of the text drawn inside the diagram -- field and line "
            "names, notes, your annotations.  It is the size of the "
            "commonest of them (on a classification diagram, the field "
            "names); the others keep their proportion to it.  The axis "
            "titles, ticks and legend have their own font sizes.  Auto: "
            "as the diagram draws it.")
        form.addRow("Text in the plot:", self.text_size)

        self.plain_chk = QCheckBox("White, without grid")
        self.plain_chk.setToolTip(
            "A white background with no grid lines -- on a triangle, "
            "without its 10 % lines.  The diagram's own fields and "
            "reference lines stay.")
        form.addRow("Background:", self.plain_chk)

        self.ticks_combo = QComboBox()
        for label, code in TICK_CHOICES:
            self.ticks_combo.addItem(label, code)
        self.ticks_combo.setToolTip(
            "Which tick marks the X and Y axes carry.  The numbers stay "
            "on the major ticks.  An axis of names -- a spider diagram's "
            "elements, a box plot's categories -- keeps its own; a "
            "triangle has none.")
        form.addRow("Ticks:", self.ticks_combo)

        self.tick_size = QDoubleSpinBox()
        self.tick_size.setRange(0.0, 32.0)
        self.tick_size.setSingleStep(0.5)
        self.tick_size.setDecimals(1)
        self.tick_size.setSuffix(" pt")
        self.tick_size.setSpecialValueText(tr("Auto"))
        self.tick_size.setMinimumWidth(130)
        self.tick_size.setToolTip(
            "Size of the numbers along the axes (and of a spider "
            "diagram's element names).  Auto: as the diagram draws them.")
        form.addRow("Axis numbers:", self.tick_size)

        self.notation_combo = QComboBox()
        for label, code in NOTATION_CHOICES:
            self.notation_combo.addItem(label, code)
        self.notation_combo.setToolTip(
            "How the axis numbers are written: in decimals (0.1, 1, 10, "
            "100) or in scientific notation (10⁻¹, 10⁰, 10¹ on a "
            "logarithmic axis; 2×10³ on a linear one).  For the spider "
            "diagrams and every logarithmic axis.")
        form.addRow("Notation:", self.notation_combo)

        # The scale of X and of Y: the diagram's, linear or logarithmic.
        self.x_scale, self.y_scale = QComboBox(), QComboBox()
        for combo in (self.x_scale, self.y_scale):
            for label, code in SCALE_CHOICES:
                combo.addItem(label, code)
            combo.setToolTip(
                "Linear or logarithmic (Log); Auto: as the diagram draws "
                "it.  The diagram's fields and lines keep their true "
                "course on the other scale; on a logarithmic axis the "
                "samples at or below 0 fall off the frame and are counted "
                "so.  An axis with a second scale (the ε of the Sr-Nd "
                "diagram) keeps its own.")
        self.scale_row = QWidget()
        scale_layout = QHBoxLayout(self.scale_row)
        scale_layout.setContentsMargins(0, 0, 0, 0)
        scale_layout.setSpacing(4)
        scale_layout.addWidget(QLabel("X"))
        scale_layout.addWidget(self.x_scale, 1)
        scale_layout.addWidget(QLabel("Y"))
        scale_layout.addWidget(self.y_scale, 1)
        self.scale_label = QLabel("Scale:")
        form.addRow(self.scale_label, self.scale_row)
        self.scale_label.setVisible(scales)
        self.scale_row.setVisible(scales)
        self._scales_offered = scales

        self.panel_combo = QComboBox()
        self.panel_combo.setToolTip(
            "Each panel of this diagram has its own axes, and its own "
            "limits.")
        self.panel_label = QLabel("Panel:")
        form.addRow(self.panel_label, self.panel_combo)

        self.x_min, self.x_max, x_row = self._limit_row()
        self.y_min, self.y_max, y_row = self._limit_row()
        self.x_label = QLabel("X from:")
        self.y_label = QLabel("Y from:")
        form.addRow(self.x_label, x_row)
        form.addRow(self.y_label, y_row)

        self.reset_btn = QPushButton("Reset limits")
        self.reset_btn.setToolTip("Back to the diagram's own limits.")
        form.addRow("", self.reset_btn)

        self.note = QLabel("")
        self.note.setWordWrap(True)
        self.note.setStyleSheet("color: #8a5a00; font-size: 11px;")
        self.note.setVisible(False)
        form.addRow(self.note)

        # Typed limits per diagram and panel; the panels last drawn.
        self._bounds: Dict[str, Dict[str, Bounds]] = {}
        # The scales chosen per diagram: (x, y) codes; and whether the
        # panel last drawn can take them.
        self._scales: Dict[str, Tuple[str, str]] = {}
        self._scale_ok: Dict[str, Tuple[bool, bool]] = {}
        self._context = ""
        self._panels: List[Tuple[str, str]] = []      # (key, label)
        self._auto: Dict[str, Tuple] = {}             # key -> auto limits
        self._auto_text: Optional[float] = None
        self._last_text = 0.0
        self._loading = False

        self._timer = QTimer(self)
        self._timer.setSingleShot(True)
        self._timer.setInterval(150)
        self._timer.timeout.connect(self.changed.emit)

        self.text_size.valueChanged.connect(self._on_text_size)
        self.plain_chk.toggled.connect(self._on_style)
        self.ticks_combo.currentIndexChanged.connect(self._on_style)
        self.tick_size.valueChanged.connect(self._on_style)
        self.notation_combo.currentIndexChanged.connect(self._on_style)
        for combo in (self.x_scale, self.y_scale):
            combo.currentIndexChanged.connect(self._on_scale)
        for edit in (self.x_min, self.x_max, self.y_min, self.y_max):
            edit.editingFinished.connect(self._on_edited)
        self.reset_btn.clicked.connect(self.reset_limits)
        self.panel_combo.currentIndexChanged.connect(self._on_panel)
        self._show_panels(False)

    def _limit_row(self):
        low, high = QLineEdit(), QLineEdit()
        for edit in (low, high):
            edit.setMinimumWidth(50)
            edit.setToolTip("Empty: the diagram's own limit (shown in "
                            "grey).")
        row = QHBoxLayout()
        row.setSpacing(4)
        row.addWidget(low, 1)
        row.addWidget(QLabel("to"))
        row.addWidget(high, 1)
        return low, high, row

    # ------------------------------------------------------------------
    # What the user set
    # ------------------------------------------------------------------
    def settings(self, panel: str = WHOLE) -> FrameSettings:
        """The settings of *panel* (of the whole figure by default)."""
        bounds = self._stored(panel)
        x0, x1, y0, y1 = (_number(t) for t in bounds)
        x_scale, y_scale = self._chosen_scales()
        return FrameSettings(text_size=float(self.text_size.value()),
                             x_min=x0, x_max=x1, y_min=y0, y_max=y1,
                             x_scale=x_scale, y_scale=y_scale,
                             **self._look())

    def _chosen_scales(self) -> Tuple[str, str]:
        if not self._scales_offered:
            return "auto", "auto"
        return (self.x_scale.currentData() or "auto",
                self.y_scale.currentData() or "auto")

    def _store_scales(self) -> None:
        if self._loading:
            return
        chosen = self._chosen_scales()
        if chosen == ("auto", "auto"):
            self._scales.pop(self._context, None)
        else:
            self._scales[self._context] = chosen

    def _load_scales(self) -> None:
        x_scale, y_scale = self._scales.get(self._context, ("auto", "auto"))
        was, self._loading = self._loading, True
        try:
            for combo, code in ((self.x_scale, x_scale),
                                (self.y_scale, y_scale)):
                combo.setCurrentIndex(max(combo.findData(code), 0))
        finally:
            self._loading = was

    def _ticks(self) -> str:
        return self.ticks_combo.currentData() or "auto"

    def _look(self) -> dict:
        """Background, ticks and axis numbers: the view's, every panel."""
        return dict(plain=self.plain_chk.isChecked(), ticks=self._ticks(),
                    tick_size=float(self.tick_size.value()),
                    notation=self.notation_combo.currentData() or "auto")

    def _style(self) -> FrameSettings:
        """The settings that go to the whole figure, not a panel."""
        return FrameSettings(text_size=float(self.text_size.value()),
                             **self._look())

    def _stored(self, panel: str) -> Bounds:
        self._store_edits()
        return self._bounds.get(self._context, {}).get(panel, _EMPTY)

    def _current_panel(self) -> str:
        if self._panels and self.panel_combo.currentIndex() >= 0:
            return self._panels[self.panel_combo.currentIndex()][0]
        return WHOLE

    def _edits(self) -> Bounds:
        return (self.x_min.text().strip(), self.x_max.text().strip(),
                self.y_min.text().strip(), self.y_max.text().strip())

    def _store_edits(self) -> None:
        if self._loading:
            return
        bounds = self._edits()
        table = self._bounds.setdefault(self._context, {})
        if bounds == _EMPTY:
            table.pop(self._current_panel(), None)
        else:
            table[self._current_panel()] = bounds

    def _load_edits(self) -> None:
        bounds = self._bounds.get(self._context, {}).get(
            self._current_panel(), _EMPTY)
        self._loading = True
        try:
            for edit, text in zip((self.x_min, self.x_max, self.y_min,
                                   self.y_max), bounds):
                edit.setText(text)
        finally:
            self._loading = False
        self._show_placeholders()

    # ------------------------------------------------------------------
    # The diagram shown
    # ------------------------------------------------------------------
    def set_context(self, key) -> None:
        """Show the limits of diagram *key*."""
        key = str(key or "")
        if key == self._context:
            return
        self._store_edits()
        self._store_scales()
        self._context = key
        self._panels = []
        self._show_panels(False)
        self._load_edits()
        self._load_scales()

    def apply(self, figure, *, axes=None,
              panels: Optional[Sequence[Tuple[str, str, object]]] = None,
              auto_limits=None) -> FrameResult:
        """Apply the settings to the drawn *figure*.

        *panels*, for a diagram of distinct panels, is ``[(key, label,
        ax)]``: each gets its own limits.  *ax* may be a list of axes
        that share them -- the same panel drawn once per group
        (:func:`panels_across`).  Otherwise the limits go to
        every axes of *axes* (default: the figure's) that takes them.
        Returns the result for the first panel; ``result.frames`` maps
        each panel's key (``""`` without panels) to its frame.
        *auto_limits* stands for the diagram's own limits when the view
        applied the typed ones itself, before drawing (the map).
        """
        self._store_edits()
        frames: Dict[str, Tuple] = {}
        if panels:
            self._set_panels([(str(k), label) for k, label, _ax in panels])
            result = None
            problems: List[str] = []
            for key, _label, ax in panels:
                shared = list(ax) if isinstance(ax, (list, tuple)) else [ax]
                part = plot_frame.apply(figure, self.settings(str(key)),
                                        shared, text=False, style=False,
                                        relayout=False)
                self._auto[str(key)] = (part.auto_limits, part.x_limits,
                                        part.y_limits)
                self._scale_ok[str(key)] = (part.x_scale, part.y_scale)
                if part.frame is not None:
                    frames[str(key)] = part.frame
                problems += [p for p in part.problems if p not in problems]
                result = result or part
            whole = self._style()
            text_part = plot_frame.apply(figure, whole, limits=False,
                                         relayout=False)
            result.auto_text_size = text_part.auto_text_size
            result.problems = tuple(problems)
            if any(self.settings(str(k)).has_limits for k, _l, _a in panels) \
                    or not whole.is_default:
                plot_frame.redo_layout(figure)
        else:
            self._set_panels([])
            result = plot_frame.apply(figure, self.settings(), axes)
            if auto_limits is not None and result.auto_limits is not None:
                result.auto_limits = auto_limits
            self._auto[WHOLE] = (result.auto_limits, result.x_limits,
                                 result.y_limits)
            self._scale_ok[WHOLE] = (result.x_scale, result.y_scale)
            if result.frame is not None:
                frames[WHOLE] = result.frame
        result.frames = frames
        self._auto_text = result.auto_text_size
        self._show_result(result)
        return result

    def _set_panels(self, panels: List[Tuple[str, str]]) -> None:
        if panels == self._panels:
            return
        current = self._current_panel()
        self._store_edits()
        self._panels = panels
        self._loading = True
        try:
            self.panel_combo.clear()
            for _key, label in panels:
                self.panel_combo.addItem(label)
            keys = [k for k, _l in panels]
            self.panel_combo.setCurrentIndex(
                keys.index(current) if current in keys else 0)
        finally:
            self._loading = False
        self._show_panels(len(panels) > 1)
        self._load_edits()

    def _show_panels(self, show: bool) -> None:
        self.panel_label.setVisible(show)
        self.panel_combo.setVisible(show)

    def _show_result(self, result: FrameResult) -> None:
        self._show_placeholders()
        if self._auto_text:
            self.text_size.setSpecialValueText(
                tr("Auto ({size} pt)").format(size=f"{self._auto_text:g}"))
        else:
            self.text_size.setSpecialValueText(tr("Auto"))
        notes = [tr(p) for p in result.problems]
        self.note.setText("\n".join(notes))
        self.note.setVisible(bool(notes))

    def _show_placeholders(self) -> None:
        auto, x_ok, y_ok = self._auto.get(self._current_panel(),
                                          (None, False, False))
        for edits, ok, which in (((self.x_min, self.x_max), x_ok, 0),
                                 ((self.y_min, self.y_max), y_ok, 1)):
            for i, edit in enumerate(edits):
                edit.setEnabled(ok)
                if ok and auto is not None:
                    edit.setPlaceholderText(_short(sorted(auto[which])[i]))
                else:
                    edit.setPlaceholderText("")
        for label, ok in ((self.x_label, x_ok), (self.y_label, y_ok)):
            label.setEnabled(ok)
        # A scale for numbers only: not a triangle's, not a list of
        # names, not an axis carrying a second scale (Sr-Nd's ε).
        x_sc, y_sc = self._scale_ok.get(self._current_panel(),
                                        (x_ok, y_ok))
        self.x_scale.setEnabled(x_sc)
        self.y_scale.setEnabled(y_sc)
        none = not (x_ok or y_ok)
        self.reset_btn.setEnabled(not none)
        tip = ("This diagram has no X-Y axes to limit: a triangle is "
               "drawn whole." if none else
               "Empty: the diagram's own limit (shown in grey).")
        for edit in (self.x_min, self.x_max, self.y_min, self.y_max):
            edit.setToolTip(tip)
        if not x_ok and y_ok:
            for edit in (self.x_min, self.x_max):
                edit.setToolTip("The X axis of this diagram is a list of "
                                "names; choose them above.")

    # ------------------------------------------------------------------
    # The user's changes
    # ------------------------------------------------------------------
    def _on_edited(self) -> None:
        if self._loading:
            return
        before = self._bounds.get(self._context, {}).get(
            self._current_panel(), _EMPTY)
        self._store_edits()
        if self._edits() != before:
            self._timer.start()

    def _on_text_size(self, value: float) -> None:
        if self._loading:
            self._last_text = value
            return
        # One step up from Auto starts from the size drawn, not from 0.5.
        step = self.text_size.singleStep()
        if (self._last_text == 0.0 and abs(value - step) < 1e-9
                and self._auto_text):
            self._last_text = self._auto_text + step
            self.text_size.setValue(round(self._last_text * 2) / 2)
            return
        self._last_text = value
        self._timer.start()

    def _on_style(self, *_args) -> None:
        if not self._loading:
            self._timer.start()

    def _on_scale(self, *_args) -> None:
        if not self._loading:
            self._store_scales()
            self._timer.start()

    def _on_panel(self, _index: int) -> None:
        if self._loading:
            return
        self._load_edits()

    def reset_limits(self) -> None:
        """Every limit of the diagram shown back to the diagram's own."""
        self._bounds.pop(self._context, None)
        self._load_edits()
        self._timer.start()

    # ------------------------------------------------------------------
    # Sessions
    # ------------------------------------------------------------------
    def state(self) -> dict:
        self._store_edits()
        limits = {ctx: {panel: list(b) for panel, b in table.items()}
                  for ctx, table in self._bounds.items() if table}
        self._store_scales()
        return {"text_size": float(self.text_size.value()),
                "scales": {ctx: list(pair)
                           for ctx, pair in self._scales.items()},
                "plain": self.plain_chk.isChecked(),
                "ticks": self._ticks(),
                "tick_size": float(self.tick_size.value()),
                "notation": self.notation_combo.currentData() or "auto",
                "limits": limits}

    def restore(self, state: Optional[dict]) -> None:
        if not isinstance(state, dict):
            return
        self._loading = True
        try:
            size = state.get("text_size")
            if isinstance(size, (int, float)):
                self._last_text = float(size)
                self.text_size.setValue(float(size))
            self.plain_chk.setChecked(bool(state.get("plain", False)))
            index = self.ticks_combo.findData(state.get("ticks", "auto"))
            self.ticks_combo.setCurrentIndex(max(index, 0))
            tick_size = state.get("tick_size")
            self.tick_size.setValue(float(tick_size) if isinstance(
                tick_size, (int, float)) else 0.0)
            index = self.notation_combo.findData(
                state.get("notation", "auto"))
            self.notation_combo.setCurrentIndex(max(index, 0))
            self._scales = {}
            for ctx, pair in (state.get("scales") or {}).items():
                if (isinstance(pair, (list, tuple)) and len(pair) == 2
                        and all(p in ("auto", "linear", "log")
                                for p in pair)):
                    self._scales[str(ctx)] = (str(pair[0]), str(pair[1]))
            self._bounds = {}
            for ctx, table in (state.get("limits") or {}).items():
                if not isinstance(table, dict):
                    continue
                kept = {}
                for panel, bounds in table.items():
                    if isinstance(bounds, (list, tuple)) and len(bounds) == 4:
                        kept[str(panel)] = tuple(str(b) for b in bounds)
                if kept:
                    self._bounds[str(ctx)] = kept
        finally:
            self._loading = False
        self._load_edits()
        self._load_scales()
