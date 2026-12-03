"""Axis limits and in-plot text size, as the user sets them.

Requested by Darío: every diagram's X and Y limits, and the size of the
text a diagram carries -- field names, boundary names, notes, the
user's own annotations -- set from the diagram's panel.  Each view
draws its diagram as it always has; :func:`apply` then changes the
finished figure, so the same few lines serve the templates, the
spider and isotope diagrams, the map and the statistics plots alike.

* **Limits** go on every axes whose coordinates admit them
  (:mod:`birds.coordinates`): X and Y on a plain diagram, Y alone on a
  spider diagram, none on a triangle.  A bound left empty keeps the
  diagram's own.  A sample the new frame leaves out is flagged at the
  edge, as the published frames flag theirs.
* **Text size** is the size of the commonest text in the plot -- on a
  classification diagram, the field names; every other text in the plot
  keeps its proportion to it, so a heading drawn larger stays larger.
  The axis titles, ticks and legend have their own controls and are
  left alone, and so are a triangle's apex names, which follow the axis
  font.
* **A plain background** -- white, without grid lines (on a triangle,
  without its 10 % lines) -- and **which ticks** the X and Y axes carry:
  the major, the minor or both.  The numbers stay on the major ticks; a
  list of names (a spider diagram's elements, a box plot's categories)
  keeps its ticks as they are.
* **The scale** of X and of Y -- linear or logarithmic -- on any plot
  with numbers on that axis (requested by Darío).  A diagram's fields
  and lines are straight between their points on the scale they were
  drawn on -- the data's on a linear diagram, the logarithms' on
  Pearce's log-log one; drawn on the other scale they are redrawn
  through enough points to keep that course, so a boundary stays where
  the diagram put it.  On a logarithmic axis the samples at or below 0
  fall off the frame, and are flagged and counted as such.  An axis
  carrying a second scale (the ε of the Sr-Nd diagram) keeps its own.
* **The axis numbers** -- their size, and whether they are written in
  decimals (0.1, 1, 10, 100) or in scientific notation (10⁻¹, 10⁰, 10¹
  on a logarithmic axis, 2×10³ on a linear one).  Requested by Darío
  for the spider diagrams and the logarithmic axes.
"""

from __future__ import annotations

import math
from collections import Counter
from dataclasses import dataclass
from typing import List, Optional, Tuple

from .coordinates import frame_of

#: The ``gid`` of an annotation's text, of a triangle's apex names and
#: of the grid lines a template draws itself (a triangle's 10 % lines).
ANNOTATION_GID = "birds-annotation"
APEX_GID = "birds-apex"
GRID_GID = "birds-grid"
OFFFRAME_LABEL = "_offframe"

#: Which ticks the axes carry: as drawn, the major, the minor, both.
TICKS = ("auto", "major", "minor", "both")
#: How the axis numbers are written: as drawn, decimal, scientific.
NOTATIONS = ("auto", "decimal", "scientific")
#: An axis's scale: as drawn, linear, logarithmic.
SCALES = ("auto", "linear", "log")
#: Points a straight stretch of a line is drawn through on a new scale.
DENSITY = 32


@dataclass
class FrameSettings:
    """What the user set.  ``text_size`` 0, a bound ``None``, ``plain``
    off and ``ticks`` "auto" leave the diagram as it draws itself."""
    text_size: float = 0.0
    x_min: Optional[float] = None
    x_max: Optional[float] = None
    y_min: Optional[float] = None
    y_max: Optional[float] = None
    plain: bool = False
    ticks: str = "auto"
    tick_size: float = 0.0
    notation: str = "auto"
    x_scale: str = "auto"
    y_scale: str = "auto"

    @property
    def has_limits(self) -> bool:
        return any(v is not None for v in (self.x_min, self.x_max,
                                           self.y_min, self.y_max))

    @property
    def has_scale(self) -> bool:
        return self.x_scale in ("linear", "log") or self.y_scale in (
            "linear", "log")

    @property
    def has_style(self) -> bool:
        return (self.plain or self.ticks != "auto" or bool(self.tick_size)
                or self.notation != "auto")

    @property
    def is_default(self) -> bool:
        return (not self.text_size and not self.has_limits
                and not self.has_style and not self.has_scale)


@dataclass
class FrameResult:
    """What :func:`apply` found and did, for the panel to show."""
    #: The diagram's own limits on its first limitable axes, before any
    #: bound was applied: ``((x0, x1), (y0, y1))``, or None.
    auto_limits: Optional[Tuple[Tuple[float, float],
                                Tuple[float, float]]] = None
    #: Whether X and Y take limits on this diagram.
    x_limits: bool = False
    y_limits: bool = False
    #: Whether X and Y can change scale (numbers, no second scale).
    x_scale: bool = False
    y_scale: bool = False
    #: The size of the commonest text in the plot, as the diagram drew it.
    auto_text_size: Optional[float] = None
    #: Why a bound was not applied, in English (translated for display).
    problems: Tuple[str, ...] = ()
    #: The frame of the first limitable axes once limits were applied,
    #: for the sample tally; None when no bound is set.
    frame: Optional[Tuple[Tuple[float, float], Tuple[float, float]]] = None
    #: The frame of each panel the user limited, by the panel's key
    #: (``""`` for a figure whose panels share the limits).
    frames: Optional[dict] = None


# ---------------------------------------------------------------------------
# Text
# ---------------------------------------------------------------------------

def plot_texts(figure, *, annotations: bool = True) -> List:
    """The texts drawn inside the figure's axes -- not axis titles,
    ticks or legends, and not a triangle's apex names."""
    found = []
    for ax in figure.axes:
        for text in ax.texts:
            gid = text.get_gid()
            if gid == APEX_GID:
                continue
            if gid == ANNOTATION_GID and not annotations:
                continue
            if not str(text.get_text()).strip():
                continue
            found.append(text)
    return found


def reference_size(figure) -> Optional[float]:
    """The size of the commonest text the diagram itself draws (the
    user's annotations when it draws none); the smaller on a tie."""
    texts = (plot_texts(figure, annotations=False)
             or plot_texts(figure, annotations=True))
    if not texts:
        return None
    counts = Counter(round(float(t.get_fontsize()), 2) for t in texts)
    best = max(counts.values())
    return min(size for size, n in counts.items() if n == best)


def scale_texts(figure, size: float) -> Optional[float]:
    """Put the commonest text at *size* pt and every other in proportion.
    Returns the size the diagram drew it at."""
    reference = reference_size(figure)
    if reference is None or not size or reference <= 0:
        return reference
    factor = float(size) / reference
    for text in plot_texts(figure):
        text.set_fontsize(float(text.get_fontsize()) * factor)
    return reference


# ---------------------------------------------------------------------------
# Limits
# ---------------------------------------------------------------------------

def limit_axes(figure, axes=None) -> list:
    """``[(ax, frame)]`` for the axes whose coordinates take limits on
    at least one side -- every one of *axes*, or of the figure."""
    out = []
    for ax in (figure.axes if axes is None else axes):
        frame = frame_of(ax)
        if frame is not None and (frame.x_limits or frame.y_limits):
            out.append((ax, frame))
    return out


def typed_bounds(current, low, high, log: bool, axis: str):
    """New limits from *current* with the user's *low*/*high*, keeping a
    reversed axis reversed.  ``(limits, problem)``."""
    a, b = current
    lo, hi = sorted((a, b))
    new_lo = lo if low is None else float(low)
    new_hi = hi if high is None else float(high)
    if log and ((low is not None and low <= 0)
                or (high is not None and high <= 0)):
        return None, f"{axis} is logarithmic: its limits must be above 0."
    if not (math.isfinite(new_lo) and math.isfinite(new_hi)):
        return None, None
    if new_lo >= new_hi:
        return None, f"{axis}: the minimum must be below the maximum."
    return ((new_hi, new_lo) if a > b else (new_lo, new_hi)), None


def apply_limits(ax, frame, settings: FrameSettings) -> List[str]:
    """Set the user's bounds on *ax*; the problems found."""
    problems = []
    if frame.x_limits and (settings.x_min is not None
                           or settings.x_max is not None):
        limits, problem = typed_bounds(ax.get_xlim(), settings.x_min,
                                  settings.x_max,
                                  ax.get_xscale() == "log", "X")
        if limits is not None:
            ax.set_xlim(*limits)
            ax.set_autoscalex_on(False)
        if problem:
            problems.append(problem)
    if frame.y_limits and (settings.y_min is not None
                           or settings.y_max is not None):
        limits, problem = typed_bounds(ax.get_ylim(), settings.y_min,
                                  settings.y_max,
                                  ax.get_yscale() == "log", "Y")
        if limits is not None:
            ax.set_ylim(*limits)
            ax.set_autoscaley_on(False)
        if problem:
            problems.append(problem)
    return problems


def _along(a: float, b: float, t, log: bool):
    """Points from *a* to *b* at fractions *t*: evenly in the values, or
    in their logarithms when *log* (and both are above 0)."""
    import numpy as np
    if log and a > 0 and b > 0:
        return np.exp(np.log(a) + (np.log(b) - np.log(a)) * t)
    return a + (b - a) * t


def _densified(xs, ys, steps: int = DENSITY, *, log_x: bool = False,
               log_y: bool = False):
    """The polyline (*xs*, *ys*) through *steps* points per stretch,
    straight on the scale it was drawn on (*log_x*, *log_y*) -- a gap
    (NaN) stays a gap -- and where each of its own points went, for the
    markers."""
    import numpy as np
    xs = np.asarray(xs, dtype=float)
    ys = np.asarray(ys, dtype=float)
    if len(xs) < 2:
        return xs, ys, list(range(len(xs)))
    out_x, out_y, marks = [xs[:1]], [ys[:1]], [0]
    size = 1
    t = np.linspace(0.0, 1.0, steps + 1)[1:]
    for i in range(1, len(xs)):
        x0, y0, x1, y1 = xs[i - 1], ys[i - 1], xs[i], ys[i]
        if not np.isfinite([x0, y0, x1, y1]).all():
            out_x.append(xs[i:i + 1])
            out_y.append(ys[i:i + 1])
            size += 1
        else:
            out_x.append(_along(x0, x1, t, log_x))
            out_y.append(_along(y0, y1, t, log_y))
            size += steps
        marks.append(size - 1)
    return np.concatenate(out_x), np.concatenate(out_y), marks


def densify(ax) -> None:
    """Redraw *ax*'s lines and polygons through many points, so a
    stretch straight in the data keeps its true course on a scale the
    diagram was not drawn on."""
    from matplotlib.patches import Polygon
    # Straight on the scale the diagram was drawn on.
    logs = dict(log_x=ax.get_xscale() == "log",
                log_y=ax.get_yscale() == "log")
    for line in ax.lines:
        if line.get_label() == OFFFRAME_LABEL:
            continue
        if line.get_linestyle() in ("None", "none", "", " "):
            continue                       # markers only: points, not lines
        xs, ys = line.get_data()
        try:
            dense_x, dense_y, marks = _densified(xs, ys, **logs)
        except (TypeError, ValueError):
            continue                       # names on a list axis
        line.set_data(dense_x, dense_y)
        if line.get_marker() not in (None, "None", "none", "", " "):
            line.set_markevery(marks)      # the markers where they were
    for patch in ax.patches:
        if isinstance(patch, Polygon):
            xy = patch.get_xy()
            if len(xy) >= 2:
                xs, ys, _marks = _densified(xy[:, 0], xy[:, 1], **logs)
                patch.set_xy(list(zip(xs, ys)))


def _smallest_positive(ax, axis: str) -> Optional[float]:
    """The smallest value above 0 drawn on *axis* ("x" or "y")."""
    import numpy as np
    found = []
    for collection in ax.collections:
        offsets = collection.get_offsets()
        if offsets is not None and len(offsets):
            values = np.asarray(offsets, dtype=float)[:, 0 if axis == "x"
                                                      else 1]
            found.append(values)
    for line in ax.lines:
        try:
            values = np.asarray(line.get_xdata() if axis == "x"
                                else line.get_ydata(), dtype=float)
        except (TypeError, ValueError):
            continue
        found.append(values)
    if not found:
        return None
    values = np.concatenate(found)
    values = values[np.isfinite(values) & (values > 0)]
    return float(values.min()) if values.size else None


def has_second_scale(ax, axis: str) -> bool:
    """Whether *ax* carries a second scale along *axis* ("x" or "y"),
    tied to the first by a function (the Sr-Nd diagram's εSr and εNd):
    that function does not survive a change of scale."""
    for child in getattr(ax, "child_axes", []):
        if getattr(child, "_orientation", None) == axis:
            return True
    return False


def scale_axes(ax, frame) -> tuple:
    """Whether X and Y of *ax* can change scale: numbers, and no second
    scale tied to them."""
    return (bool(frame.x_limits) and not has_second_scale(ax, "x"),
            bool(frame.y_limits) and not has_second_scale(ax, "y"))


def apply_scales(ax, frame, settings: FrameSettings) -> bool:
    """Put *ax*'s numeric axes on the scale asked for; whether one
    changed.  A lower limit at or below 0 goes, on a logarithmic axis,
    to just under the smallest positive value drawn."""
    changed = False
    x_ok, y_ok = scale_axes(ax, frame)
    for name, numeric, want in (("x", x_ok, settings.x_scale),
                                ("y", y_ok, settings.y_scale)):
        if not numeric or want not in ("linear", "log"):
            continue
        get_scale = ax.get_xscale if name == "x" else ax.get_yscale
        if get_scale() == want:
            continue
        if not changed:
            densify(ax)
            changed = True
        get_lim = ax.get_xlim if name == "x" else ax.get_ylim
        set_lim = ax.set_xlim if name == "x" else ax.set_ylim
        set_scale = ax.set_xscale if name == "x" else ax.set_yscale
        a, b = get_lim()
        lo, hi = sorted((a, b))
        if want == "log":
            if lo <= 0:
                smallest = _smallest_positive(ax, name)
                lo = (smallest / 2 if smallest is not None
                      and smallest < hi else hi / 1000)
            set_scale("log")
        else:
            set_scale("linear")
        set_lim(*((hi, lo) if a > b else (lo, hi)))
    return changed


def fit_texts(ax) -> None:
    """Keep the diagram's names inside the new frame.  Matplotlib does
    not clip text, so a field name the narrower limits leave outside --
    Phonolite on a TAS cut at 66 % SiO₂ -- would be drawn beyond the
    axes, over the tick labels or the legend.  A name placed outside the
    frame is hidden; one inside is clipped at its edge.  Annotations
    keep their own rule (their arrow head must be inside)."""
    from matplotlib.text import Annotation
    x0, x1 = sorted(ax.get_xlim())
    y0, y1 = sorted(ax.get_ylim())
    for text in ax.texts:
        if isinstance(text, Annotation) or text.get_gid() in (
                APEX_GID, ANNOTATION_GID):
            continue
        if text.get_transform() is not ax.transData:
            continue                    # placed on the axes, not the data
        try:
            x, y = (float(v) for v in text.get_position())
        except (TypeError, ValueError):
            continue
        if x0 <= x <= x1 and y0 <= y <= y1:
            text.set_clip_on(True)
        else:
            text.set_visible(False)


def remark_offframe(ax) -> None:
    """Flag again, at the new edges, the samples outside the frame."""
    for line in list(ax.lines):
        if line.get_label() == OFFFRAME_LABEL:
            line.remove()
    from .diagrams.templates.base import Diagram
    Diagram._mark_offframe(ax)


# ---------------------------------------------------------------------------
# Background and ticks
# ---------------------------------------------------------------------------

def plain_background(figure) -> None:
    """White behind every plot, and no grid: matplotlib's, or the lines
    a template draws as one."""
    figure.set_facecolor("white")
    for ax in figure.axes:
        if ax.get_label() == "<colorbar>":
            continue
        ax.grid(False, which="both")
        ax.set_facecolor("white")
        for line in ax.lines:
            if line.get_gid() == GRID_GID:
                line.set_visible(False)


def set_ticks(figure, which: str) -> None:
    """Major, minor or both ticks on every numeric X or Y axis.  "minor"
    hides the major tick marks and keeps their numbers."""
    from matplotlib.ticker import AutoMinorLocator, LogLocator, NullLocator
    if which not in TICKS or which == "auto":
        return
    for ax in figure.axes:
        frame = frame_of(ax)
        if frame is None or not ax.axison:
            continue
        for name, numeric in (("x", frame.x_limits), ("y", frame.y_limits)):
            if not numeric:
                continue                   # names, not numbers
            axis = ax.xaxis if name == "x" else ax.yaxis
            if which == "major":
                axis.set_minor_locator(NullLocator())
            else:
                log = (ax.get_xscale() if name == "x"
                       else ax.get_yscale()) == "log"
                axis.set_minor_locator(LogLocator(base=10, subs="auto")
                                       if log else AutoMinorLocator())
            if which == "minor":
                ax.tick_params(axis=name, which="major", length=0)


def decimal_text(value: float) -> str:
    """*value* written out in decimals: 0.001, 0.5, 20, 1000."""
    import numpy as np
    if value == 0 or not math.isfinite(value):
        return "0" if value == 0 else ""
    value = float(f"{value:.10g}")          # 0.30000000000000004 → 0.3
    return np.format_float_positional(value, unique=True, trim="-")


def scientific_text(value: float) -> str:
    """*value* as mathtext in scientific notation: 10³, 2.5×10³."""
    if value == 0 or not math.isfinite(value):
        return "0" if value == 0 else ""
    exponent = int(math.floor(math.log10(abs(value))))
    mantissa = value / 10 ** exponent
    text = f"{mantissa:.3g}"
    if text in ("1", "-1"):
        sign = "-" if text == "-1" else ""
        return f"${sign}10^{{{exponent}}}$"
    if text in ("10", "-10"):               # rounding carried over
        sign = "-" if text == "-10" else ""
        return f"${sign}10^{{{exponent + 1}}}$"
    return f"${text}\\times10^{{{exponent}}}$"


def _formatter(inner, write):
    """A formatter writing the numbers *inner* labels with *write*, and
    leaving blank those it leaves blank (a log axis's unlabelled minor
    ticks)."""
    from matplotlib.ticker import Formatter

    class Rewritten(Formatter):
        def set_axis(self, axis):
            super().set_axis(axis)
            inner.set_axis(axis)

        def set_locs(self, locs):
            # Through the base class: matplotlib 3.11 keeps the ticks in
            # ``_locs`` and deprecates assigning ``locs``.
            super().set_locs(locs)
            inner.set_locs(locs)

        def __call__(self, x, pos=None):
            return write(x) if inner(x, pos) else ""

    return Rewritten()


def set_numbers(figure, size: float, notation: str) -> None:
    """The size of the axis numbers, and their notation on the numeric
    axes.  An axis of names keeps its names (at the size asked)."""
    from matplotlib.ticker import LogFormatterSciNotation, ScalarFormatter
    for ax in figure.axes:
        if ax.get_label() == "<colorbar>" or not ax.axison:
            continue
        if size:
            ax.tick_params(axis="both", which="both", labelsize=size)
        frame = frame_of(ax)
        if notation not in ("decimal", "scientific") or frame is None:
            continue
        for name, numeric in (("x", frame.x_limits), ("y", frame.y_limits)):
            if not numeric:
                continue
            axis = ax.xaxis if name == "x" else ax.yaxis
            log = axis.get_scale() == "log"
            if notation == "decimal":
                major = (axis.get_major_formatter() if log
                         else ScalarFormatter(useOffset=False))
                axis.set_major_formatter(_formatter(major, decimal_text))
                if log:
                    axis.set_minor_formatter(_formatter(
                        axis.get_minor_formatter(), decimal_text))
            elif log:
                axis.set_major_formatter(LogFormatterSciNotation())
            else:
                axis.set_major_formatter(_formatter(
                    ScalarFormatter(useOffset=False), scientific_text))


def style_axes(figure, settings: FrameSettings) -> None:
    if settings.plain:
        plain_background(figure)
    set_ticks(figure, settings.ticks)
    if settings.tick_size or settings.notation != "auto":
        set_numbers(figure, settings.tick_size, settings.notation)


# ---------------------------------------------------------------------------
# Together
# ---------------------------------------------------------------------------

def apply(figure, settings: Optional[FrameSettings], axes=None, *,
          limits: bool = True, text: bool = True, style: bool = True,
          relayout: bool = True) -> FrameResult:
    """Apply *settings* to the drawn *figure* -- the limits to *axes*,
    by default every axes that takes them; the text size, background
    and ticks to the whole figure -- and lay it out again.  *limits*,
    *text*, *style* and *relayout* switch a part off, for a figure
    whose panels have limits each."""
    settings = settings or FrameSettings()
    targets = limit_axes(figure, axes)
    result = FrameResult(auto_text_size=reference_size(figure))
    rescaled = False
    if limits and settings.has_scale:
        for ax, frame in targets:
            rescaled = apply_scales(ax, frame, settings) or rescaled
    if targets:
        first, frame = targets[0]
        result.auto_limits = (tuple(first.get_xlim()),
                              tuple(first.get_ylim()))
        result.x_limits, result.y_limits = frame.x_limits, frame.y_limits
        result.x_scale, result.y_scale = scale_axes(first, frame)
    problems: List[str] = []
    if limits and (settings.has_limits or rescaled):
        for ax, frame in targets:
            for problem in apply_limits(ax, frame, settings):
                if problem not in problems:
                    problems.append(problem)
            remark_offframe(ax)
            fit_texts(ax)
        if targets:
            first = targets[0][0]
            result.frame = (tuple(sorted(first.get_xlim())),
                            tuple(sorted(first.get_ylim())))
    if text and settings.text_size:
        scale_texts(figure, settings.text_size)
    if style:
        style_axes(figure, settings)
    result.problems = tuple(problems)
    if relayout and not settings.is_default:
        redo_layout(figure)
    return result


def redo_layout(figure) -> None:
    """Lay *figure* out again as its diagram last did -- new limits can
    bring wider tick labels -- when the diagram used ``tight_layout``."""
    redo = getattr(figure, "redo_layout", None)
    if callable(redo):
        redo()
