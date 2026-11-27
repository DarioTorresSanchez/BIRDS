"""Shared plot-style configuration consumed by every diagram view."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional


#: How many groups B.I.R.D.S lets you style.  It was 10, which ran short;
#: the palette below gives every one of the 25 its own colour.
MAX_GROUPS = 25

#: One colour per group, all 25 different.  The first ten are the ones
#: B.I.R.D.S always used, so existing sessions and figures keep their
#: look; the other fifteen come from matplotlib's tab20b, tab20c, Dark2,
#: Set1 and Paired palettes, picked so that every pair stays at least
#: 18 CIELAB units (Delta E) apart and reads on a white background.
DEFAULT_COLORS = (
    "#1f77b4",  # blue
    "#d62728",  # red
    "#2ca02c",  # green
    "#ff7f0e",  # orange
    "#9467bd",  # purple
    "#8c564b",  # brown
    "#e377c2",  # pink
    "#17becf",  # cyan
    "#bcbd22",  # olive
    "#7f7f7f",  # grey
    "#393b79",  # indigo
    "#637939",  # moss
    "#8c6d31",  # ochre
    "#1b9e77",  # jade
    "#7b4173",  # plum
    "#e7ba52",  # gold
    "#9c9ede",  # lavender
    "#b5cf6b",  # pistachio
    "#d6616b",  # rose
    "#a65628",  # rust
    "#000000",  # black
    "#9ecae1",  # sky
    "#ffbb78",  # apricot
    "#00796b",  # teal
    "#a1d99b",  # mint
)

#: The filled marker shapes matplotlib has; outline-only ones (+, x) would
#: lose the group colour under the black edge every sample gets.  With 15
#: shapes and 25 colours no two groups share both.
DEFAULT_MARKERS = (
    "o",  # circle
    "s",  # square
    "^",  # triangle up
    "D",  # diamond
    "v",  # triangle down
    "*",  # star
    "P",  # plus
    "X",  # cross
    "p",  # pentagon
    "h",  # hexagon
    "<",  # triangle left
    ">",  # triangle right
    "d",  # thin diamond
    "H",  # hexagon, flat
    "8",  # octagon
)


def _size_or_none(value) -> Optional[float]:
    """A saved group size, or ``None`` (follow the plot's) when it is
    missing -- a session or preset saved before groups had sizes -- or
    not a positive number."""
    try:
        size = float(value)
    except (TypeError, ValueError):
        return None
    return size if size > 0 else None


def legend_columns(n_entries: int, per_column: int = 12) -> int:
    """Columns for a legend of *n_entries*, so that a long one -- up to
    ``MAX_GROUPS`` groups -- wraps instead of running down off the axes."""
    return max(1, -(-int(n_entries) // per_column))


@dataclass
class GroupStyle:
    """Visual style for one logical group of samples.

    Attributes
    ----------
    name, color, marker
        Display properties used by every plot in B.I.R.D.S.
    visible
        Master switch. When ``False``, the group is dropped entirely
        before plotting (no markers, no hull, no legend entry). Lets
        the user mute outliers / standards / reference samples without
        altering the dataset.
    show_markers
        When ``True`` (default), the individual sample points are
        scattered with ``marker`` and ``color``. Turn off to show only
        the convex-hull envelope (set ``shaded=True`` too).
    shaded
        When ``True``, a translucent convex hull is drawn around the
        group's points. Independent of ``show_markers``, so the four
        combinations are:

        * ☑ markers ☐ hull  → just the symbols (default)
        * ☑ markers ☑ hull  → symbols + envelope
        * ☐ markers ☑ hull  → only the envelope (e.g. background field)
        * ☐ markers ☐ hull  → group is muted but kept in legend memory
    size
        The group's symbol size in points, to make one group stand out
        from the rest.  ``None`` (the default) follows the Point size
        of the whole plot.
    key
        The value of the grouping column(s) the group stands for -- its
        samples.  The name is what the legend shows and can be anything;
        the key keeps the group on its own samples when it is renamed
        and moved.  Without it a renamed group was bound to the samples
        by its position, and moving it in Edit plot left its colour and
        symbol on the samples of the group that took its place
        (reported by Darío).  ``None`` in styles from before the key.
    """

    name: str
    color: str = "#1f77b4"
    marker: str = "o"
    visible: bool = True
    show_markers: bool = True
    shaded: bool = False
    size: Optional[float] = None
    key: Optional[str] = None


@dataclass
class PlotStyle:
    """Aggregate styling state held by the main window.

    ``group_columns`` may contain up to three column names. The groups are
    defined by the unique combinations of values found in those columns.
    """

    point_size: float = 8.0
    alpha: float = 0.85
    group_columns: List[str] = field(default_factory=list)
    groups: List[GroupStyle] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.groups:
            self.groups = [
                GroupStyle(
                    name=f"Group {i + 1}",
                    color=DEFAULT_COLORS[i % len(DEFAULT_COLORS)],
                    marker=DEFAULT_MARKERS[i % len(DEFAULT_MARKERS)],
                )
                for i in range(2)
            ]

    @property
    def n_groups(self) -> int:
        return len(self.groups)

    def size_of(self, gs: Optional[GroupStyle]) -> float:
        """The symbol size of group *gs*: its own, or the plot's."""
        own = getattr(gs, "size", None)
        return float(own) if own else float(self.point_size)

    def size_scale(self, gs: Optional[GroupStyle]) -> float:
        """Group *gs*'s size relative to the plot's, for views that set
        a size of their own (the map's Markers size)."""
        return self.size_of(gs) / self.point_size if self.point_size else 1.0

    @property
    def group_column(self) -> str:
        """Backward-compat: first selected grouping column or empty string."""
        return self.group_columns[0] if self.group_columns else ""

    # ------------------------------------------------------------------
    # Session serialization
    # ------------------------------------------------------------------
    def to_dict(self) -> dict:
        """Return a JSON-safe representation of the plot style."""
        return {
            "point_size": self.point_size,
            "alpha": self.alpha,
            "group_columns": list(self.group_columns),
            "groups": [
                {
                    "name": g.name,
                    "color": g.color,
                    "marker": g.marker,
                    "visible": g.visible,
                    "show_markers": g.show_markers,
                    "shaded": g.shaded,
                    "size": g.size,
                    "key": g.key,
                }
                for g in self.groups
            ],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "PlotStyle":
        """Rebuild a PlotStyle from :meth:`to_dict` output."""
        groups = [
            GroupStyle(
                name=g.get("name", f"Group {i + 1}"),
                color=g.get("color", DEFAULT_COLORS[i % len(DEFAULT_COLORS)]),
                marker=g.get("marker", DEFAULT_MARKERS[i % len(DEFAULT_MARKERS)]),
                visible=g.get("visible", True),
                show_markers=g.get("show_markers", True),
                shaded=g.get("shaded", False),
                size=_size_or_none(g.get("size")),
                key=(str(g["key"]) if g.get("key") not in (None, "")
                     else None),
            )
            for i, g in enumerate(data.get("groups", []))
        ]
        style = cls(
            point_size=float(data.get("point_size", 8.0)),
            alpha=float(data.get("alpha", 0.85)),
            group_columns=list(data.get("group_columns", [])),
            groups=groups,
        )
        return style

    def copy_from(self, other: "PlotStyle") -> None:
        """Replace this style's contents IN-PLACE with values from *other*.

        Used by ``MainWindow.load_session`` so every view's reference to
        the shared PlotStyle object stays valid — we mutate the existing
        instance instead of swapping the binding.
        """
        self.point_size = other.point_size
        self.alpha = other.alpha
        self.group_columns = list(other.group_columns)
        self.groups = [
            GroupStyle(
                name=g.name, color=g.color, marker=g.marker,
                visible=g.visible, show_markers=g.show_markers, shaded=g.shaded,
                size=g.size, key=g.key,
            )
            for g in other.groups
        ]
