"""Annotations → *Line by coordinates…*: a line or arrow between two
points typed in the diagram's own coordinates.

Requested by Darío: a boundary from a paper, a tie line, a threshold
drawn exactly where it belongs rather than where two clicks put it.
The coordinates are the diagram's (birds/coordinates.py): X and Y on a
plain diagram, an element and a value on a spider diagram, the three
apices' proportions on a triangle -- normalised, so 20 / 30 / 50 and
0.2 / 0.3 / 0.5 are the same point -- and Q, A, P, F on the QAPF.
"""

from __future__ import annotations

from typing import List, Optional, Sequence, Tuple

from PySide6.QtWidgets import (
    QButtonGroup,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QDoubleSpinBox,
    QFormLayout,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QRadioButton,
    QVBoxLayout,
    QWidget,
)

from .. import annotations as _ann
from ..coordinates import Frame
from ..i18n import tr
from ..views.frame_group import _number
from ..views.widgets import ColorButton

#: Line styles offered, as (label, matplotlib code).
LINE_STYLES = (("Solid", "-"), ("Dashed", "--"), ("Dotted", ":"),
               ("Dash-dot", "-."))


class LineDialog(QDialog):
    """Type the two ends of a line, pick its look; :meth:`annotation`
    gives the result.  *targets* is ``[(label, frame)]``: one per panel
    the line could go on (a *Panel* choice appears when there are
    several)."""

    def __init__(self, targets: Sequence[Tuple[str, Frame]],
                 parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.setWindowTitle("Line by coordinates")
        self._targets = list(targets)
        self._fields: List[List[QWidget]] = [[], []]
        self._result = None

        outer = QVBoxLayout(self)
        outer.setSpacing(8)

        top = QFormLayout()
        self.panel_combo = QComboBox()
        for label, _frame in self._targets:
            self.panel_combo.addItem(label)
        self.panel_combo.currentIndexChanged.connect(self._build_points)
        if len(self._targets) > 1:
            top.addRow("Panel:", self.panel_combo)
        kind_row = QHBoxLayout()
        self.line_radio = QRadioButton("Line")
        self.arrow_radio = QRadioButton("Arrow")
        self.line_radio.setChecked(True)
        self._kind = QButtonGroup(self)
        for b in (self.line_radio, self.arrow_radio):
            self._kind.addButton(b)
            kind_row.addWidget(b)
        kind_row.addStretch(1)
        top.addRow("Draw:", kind_row)
        outer.addLayout(top)

        self.points_box = QGroupBox("Coordinates")
        self.points_grid = QGridLayout(self.points_box)
        self.points_grid.setHorizontalSpacing(8)
        outer.addWidget(self.points_box)
        self.points_note = QLabel("")
        self.points_note.setWordWrap(True)
        self.points_note.setStyleSheet("color: #6c7388; font-size: 11px;")
        outer.addWidget(self.points_note)

        look = QGroupBox("Look")
        form = QFormLayout(look)
        self.color_btn = ColorButton("#222222")
        form.addRow("Colour:", self.color_btn)
        self.width_spin = QDoubleSpinBox()
        self.width_spin.setRange(0.2, 10.0)
        self.width_spin.setSingleStep(0.2)
        self.width_spin.setValue(1.4)
        form.addRow("Width:", self.width_spin)
        self.style_combo = QComboBox()
        for label, code in LINE_STYLES:
            self.style_combo.addItem(label, code)
        form.addRow("Style:", self.style_combo)
        self.label_edit = QLineEdit()
        self.label_edit.setPlaceholderText("optional, at the tail")
        self.label_edit.setEnabled(False)
        form.addRow("Arrow label:", self.label_edit)
        self.arrow_radio.toggled.connect(self.label_edit.setEnabled)
        outer.addWidget(look)

        self.error = QLabel("")
        self.error.setWordWrap(True)
        self.error.setStyleSheet("color: #b13a3a;")
        self.error.setVisible(False)
        outer.addWidget(self.error)

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok
                                   | QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(self._on_accept)
        buttons.rejected.connect(self.reject)
        outer.addWidget(buttons)
        self._build_points()

    # ------------------------------------------------------------------
    def frame(self) -> Frame:
        return self._targets[max(self.panel_combo.currentIndex(), 0)][1]

    def panel_index(self) -> int:
        return max(self.panel_combo.currentIndex(), 0)

    def _build_points(self, *_args) -> None:
        while self.points_grid.count():
            item = self.points_grid.takeAt(0)
            if item.widget() is not None:
                item.widget().deleteLater()
        frame = self.frame()
        for col, field in enumerate(frame.fields, start=1):
            head = QLabel(f"<b>{field.name}</b>")
            self.points_grid.addWidget(head, 0, col)
        self._fields = [[], []]
        for row, name in enumerate(("Start", "End"), start=1):
            self.points_grid.addWidget(QLabel(tr(name)), row, 0)
            for col, field in enumerate(frame.fields, start=1):
                if field.choices:
                    widget = QComboBox()
                    for label, position in field.choices:
                        widget.addItem(label, position)
                    if row == 2:
                        widget.setCurrentIndex(len(field.choices) - 1)
                else:
                    widget = QLineEdit()
                    widget.setMinimumWidth(70)
                self.points_grid.addWidget(widget, row, col)
                self._fields[row - 1].append(widget)
        notes = {
            "ternary": "Proportions of the three apices, normalised: "
                       "20 / 30 / 50 and 0.2 / 0.3 / 0.5 are the same "
                       "point.",
            "qapf": "Modal proportions, normalised; one of Q and F must "
                    "be 0.",
            "categorical": "Pick the element; the value is on the "
                           "diagram's Y axis.",
        }
        self.points_note.setText(tr(notes.get(frame.kind, "")))
        self.points_note.setVisible(frame.kind in notes)

    def _point(self, widgets) -> Tuple[float, float]:
        values = []
        for widget, field in zip(widgets, self.frame().fields):
            if isinstance(widget, QComboBox):
                values.append(float(widget.currentData()))
                continue
            value = _number(widget.text())
            if value is None:
                raise ValueError(tr("{name}: type a number.").format(
                    name=field.name))
            values.append(value)
        try:
            return self.frame().to_xy(values)
        except ValueError as exc:
            raise ValueError(tr(str(exc))) from exc

    def _on_accept(self) -> None:
        try:
            (x1, y1), (x2, y2) = (self._point(w) for w in self._fields)
        except ValueError as exc:
            self.error.setText(str(exc))
            self.error.setVisible(True)
            return
        if (x1, y1) == (x2, y2):
            self.error.setText(tr("The two ends are the same point."))
            self.error.setVisible(True)
            return
        common = dict(x1=x1, y1=y1, x2=x2, y2=y2,
                      color=self.color_btn.color,
                      linewidth=float(self.width_spin.value()),
                      linestyle=self.style_combo.currentData())
        if self.arrow_radio.isChecked():
            self._result = _ann.ArrowAnnotation(
                label=self.label_edit.text().strip(), **common)
        else:
            self._result = _ann.LineAnnotation(**common)
        self.accept()

    def annotation(self):
        """The line or arrow typed, once accepted; else None."""
        return self._result
