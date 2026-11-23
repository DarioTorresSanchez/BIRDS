"""One panel per group: a classification diagram drawn once for each.

Requested by Darío: the Classification view's *Separate plot by group
(facet)* box, which the templates used to ignore.  Every group gets the
whole diagram -- its fields, curves and notes -- with that group's
samples alone, under the group's name, and one legend serves them all.

The templates are not changed.  Each draws into a matplotlib
*subfigure* of the canvas as it would into the whole figure, Frost's
2 × 2 grid included.  The canvas lays the panels out with constrained
layout, which handles subfigures; ``tight_layout``, which the templates
call, does not, and is skipped on a panel (:class:`_PanelFigure`).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from typing import List, Sequence, Tuple

import pandas as pd

from ..plot_style import GroupStyle, legend_columns
from .templates.base import PlotOptions


@dataclass
class Facet:
    """One group's panel: its name, its samples and the subfigure the
    diagram was drawn on."""
    label: str
    df: pd.DataFrame
    subfigure: object

    @property
    def axes(self) -> list:
        """The panel's axes, in the order the diagram made them."""
        return list(self.subfigure.axes)


class _PanelFigure:
    """A subfigure as a template expects its figure.

    Every call goes to the subfigure but ``tight_layout``, which a
    subfigure lacks: the canvas lays out all the panels at once.
    """

    def __init__(self, subfigure) -> None:
        self._subfigure = subfigure

    def __getattr__(self, name):
        return getattr(self._subfigure, name)

    def tight_layout(self, *args, **kwargs) -> None:
        return None


def grid_shape(n: int) -> Tuple[int, int]:
    """Rows and columns for *n* panels, as near a square as they come."""
    cols = max(1, math.ceil(math.sqrt(n)))
    return math.ceil(n / cols), cols


def one_group_style(plot_style, label: str, gs):
    """*plot_style* reduced to the one group *label*, drawn as *gs*.

    A template splits the samples it is given into groups again.  Given
    one group's rows and the full style, it could bind them to another
    group's style -- unnamed styles take the labels left over in order
    of appearance -- and draw group C in A's colour, under A's name.
    Without grouping columns every row is the one group, as it should be.
    """
    style = (replace(gs, name=label, visible=True) if gs is not None
             else GroupStyle(name=label))
    return replace(plot_style, group_columns=[], groups=[style])


def plot_by_group(diagram, figure, groups: Sequence[tuple], plot_style,
                  options: PlotOptions) -> List[Facet]:
    """Draw *diagram* once for each of *groups* -- the ``(label, df,
    style)`` of :func:`get_groups` -- on *figure*; return the panels.

    The panels share the diagram's frame, as they share its fields, so
    they compare at a glance; each is titled with its group.  The
    legend, which on a panel would list one group, is drawn once for
    the figure: in the grid's spare cell when there is one, else to the
    right of the panels.
    """
    figure.clear()
    figure.set_layout_engine("constrained")
    rows, cols = grid_shape(len(groups))
    cells = list(figure.subfigures(rows, cols, squeeze=False).ravel())
    quiet = replace(options, legend=replace(options.legend, visible=False))
    title = dict(fontsize=options.x_axis.font_size,
                 fontfamily=options.x_axis.font_family, fontweight="bold")
    facets: List[Facet] = []
    for cell, (label, sub, gs) in zip(cells, groups):
        diagram.plot(_PanelFigure(cell), sub,
                     one_group_style(plot_style, label, gs), quiet)
        cell.suptitle(label, **title)
        facets.append(Facet(label, sub, cell))
    _shared_legend(figure, facets, cells[len(facets):], options)
    return facets


def _shared_legend(figure, facets: Sequence[Facet], spare: Sequence,
                   options: PlotOptions) -> None:
    """One legend for every panel: each group once, and the diagram's
    own labelled lines (Irvine & Baragar, the Th / CA boundary) once."""
    legend = options.legend
    if not legend.visible:
        return
    handles, labels, seen = [], [], set()
    for facet in facets:
        for ax in facet.axes:
            for handle, label in zip(*ax.get_legend_handles_labels()):
                if label.startswith("_") or label in seen:
                    continue
                seen.add(label)
                handles.append(handle)
                labels.append(label)
    if not handles:
        return
    kwargs = dict(fontsize=legend.font_size, title=legend.title,
                  ncol=legend_columns(len(handles)))
    if spare:
        spare[0].legend(handles, labels, loc="center", **kwargs)
    else:
        figure.legend(handles, labels, loc="outside right upper", **kwargs)
