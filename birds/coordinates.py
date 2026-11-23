"""The coordinates a diagram is read in.

A line typed in by its ends (Annotations → *Line by coordinates…*) and
the axis limits a user sets both need to know what a diagram's
coordinates are: X and Y on a plain diagram; an element picked from a
list on a spider diagram's X axis; the proportions of three apices on a
triangle; Q, A, P and F on the Streckeisen double triangle.

A template that draws anything other than plain X-Y axes says so by
attaching a :class:`Frame` to its axes (:func:`attach`).  Axes left with
their X-Y axes visible and nothing attached are cartesian; axes drawn
with the axes switched off and nothing attached have no coordinates a
user could type.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass, field
from typing import Optional, Sequence, Tuple

_ATTRIBUTE = "_birds_frame"


@dataclass(frozen=True)
class Field:
    """One coordinate of a point: its name and, for an axis of named
    positions (a spider diagram's elements), the names to pick from as
    ``(name, position)``."""
    name: str
    choices: Tuple[Tuple[str, float], ...] = ()


@dataclass(frozen=True)
class Frame:
    """A diagram's coordinates.  ``fields`` are what a user types for one
    point; :meth:`to_xy` turns them into the axes' own (x, y)."""
    kind: str = "cartesian"
    fields: Tuple[Field, ...] = ()
    #: Whether a minimum and maximum make sense on X and on Y.
    x_limits: bool = True
    y_limits: bool = True
    apices: Tuple[str, ...] = field(default=())

    def to_xy(self, values: Sequence[float]) -> Tuple[float, float]:
        values = [float(v) for v in values]
        if len(values) != len(self.fields):
            raise ValueError("One value is needed for each coordinate.")
        if not all(math.isfinite(v) for v in values):
            raise ValueError("Every coordinate must be a number.")
        if self.kind == "ternary":
            return _ternary_xy(*values)
        if self.kind == "qapf":
            return _qapf_xy(*values)
        return values[0], values[1]


# ---------------------------------------------------------------------------
# The frames
# ---------------------------------------------------------------------------

def cartesian(x_name: str = "X", y_name: str = "Y") -> Frame:
    return Frame("cartesian", (Field(plain(x_name) or "X"),
                               Field(plain(y_name) or "Y")))


def categorical(names: Sequence[str], y_name: str = "Y",
                x_name: str = "X") -> Frame:
    """X a list of named positions -- 0, 1, 2… -- such as a spider
    diagram's elements; Y a value.  Limits only on Y: the elements shown
    are picked elsewhere."""
    choices = tuple((str(n), float(i)) for i, n in enumerate(names))
    return Frame("categorical", (Field(plain(x_name) or "X", choices),
                                 Field(plain(y_name) or "Y")),
                 x_limits=False)


def ternary(apices: Sequence[str]) -> Frame:
    """A triangle with apices ``(top, left, right)``."""
    names = tuple(plain(a) for a in apices)
    return Frame("ternary", tuple(Field(n) for n in names),
                 x_limits=False, y_limits=False, apices=names)


def qapf() -> Frame:
    """Streckeisen's double triangle: Q above, F below, A left, P right."""
    return Frame("qapf", tuple(Field(n) for n in "QAPF"),
                 x_limits=False, y_limits=False, apices=("Q", "A", "P", "F"))


def no_limits(frame: Frame) -> Frame:
    """*frame* with neither axis open to limits."""
    return Frame(frame.kind, frame.fields, False, False, frame.apices)


def y_only(frame: Frame) -> Frame:
    """*frame* with limits on Y alone: categories across (a box plot)."""
    return Frame(frame.kind, frame.fields, False, True, frame.apices)


# ---------------------------------------------------------------------------
# Axes
# ---------------------------------------------------------------------------

def attach(ax, frame: Optional[Frame]) -> None:
    """Say what *ax*'s coordinates are.  ``None`` marks axes with none a
    user could type (a pie chart, a legend's spare cell)."""
    setattr(ax, _ATTRIBUTE, frame if frame is not None else False)


def frame_of(ax) -> Optional[Frame]:
    """*ax*'s coordinates, or ``None`` when it has none to type."""
    if ax is None:
        return None
    if ax.get_label() == "<colorbar>":
        return None
    attached = getattr(ax, _ATTRIBUTE, None)
    if attached is False:
        return None
    if attached is not None:
        return attached
    if not ax.axison:
        return None
    return cartesian(ax.get_xlabel(), ax.get_ylabel())


# ---------------------------------------------------------------------------
# Conversions
# ---------------------------------------------------------------------------

def _ternary_xy(a: float, b: float, c: float) -> Tuple[float, float]:
    """(top, left, right) to the plane, as ``base.ternary_to_xy``."""
    if min(a, b, c) < 0:
        raise ValueError("Proportions cannot be negative.")
    total = a + b + c
    if total <= 0:
        raise ValueError("The three proportions add up to nothing.")
    a, c = a / total, c / total
    return 0.5 * (2 * c + a), (math.sqrt(3) / 2.0) * a


def _qapf_xy(q: float, a: float, p: float, f: float) -> Tuple[float, float]:
    """Q, A, P, F to the plane, as ``petrography._QAPFDiagram``."""
    if min(q, a, p, f) < 0:
        raise ValueError("Proportions cannot be negative.")
    if q > 0 and f > 0:
        raise ValueError("A rock cannot carry both quartz and a "
                         "feldspathoid: one of Q and F must be 0.")
    feldspar = a + p
    if f > 0:
        s = -100.0 * f / (f + feldspar)
    elif q + feldspar > 0:
        s = 100.0 * q / (q + feldspar)
    else:
        raise ValueError("The four proportions add up to nothing.")
    r = 100.0 * p / feldspar if feldspar > 0 else 50.0
    from .diagrams.templates.petrography import qapf_xy
    x, y = qapf_xy(s, r)
    return float(x), float(y)


# ---------------------------------------------------------------------------
# Names
# ---------------------------------------------------------------------------

_GREEK = {"varepsilon": "ε", "epsilon": "ε", "delta": "δ", "Delta": "Δ",
          "alpha": "α", "beta": "β", "gamma": "γ", "mu": "μ", "sigma": "σ",
          "times": "×", "cdot": "·", "pm": "±", "leq": "≤", "geq": "≥"}


def plain(label) -> str:
    """*label* without matplotlib's mathtext: ``Na$_2$O`` → ``Na2O``."""
    text = str(label or "").replace("\n", " ")
    text = re.sub(r"\\mathrm\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\([A-Za-z]+)",
                  lambda m: _GREEK.get(m.group(1), ""), text)
    text = re.sub(r"[$_^{}]", "", text)
    return " ".join(text.split())
