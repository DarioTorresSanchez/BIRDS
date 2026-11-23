"""The colour picker of a group keeps the plain grey of a dialog.

Reported on Windows: picking a group's colour in Edit plot opened a
picker whose whole background was the group's colour.  The swatch
button set a style sheet with no selector, which cascades to every
child of the button -- and the picker was opened as one.  macOS shows
its own picker, untouched; Windows shows Qt's, which took the style.
The swatch's style is now scoped to the button, and the picker opens
as a child of the window.
"""

from __future__ import annotations

import pytest
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtWidgets import QColorDialog, QDialog, QStyleFactory, QVBoxLayout

from birds.views.widgets import ColorButton

RED = "#d62728"


def _picker_share_of(colour: str, button: ColorButton, qapp) -> float:
    """How much of a picker opened under *button* is painted *colour*,
    drawn as Windows draws it: Qt's own dialog, not the system's."""
    dialog = QColorDialog(QColor(button.color), button)
    dialog.setOption(QColorDialog.ColorDialogOption.DontUseNativeDialog, True)
    dialog.setStyle(QStyleFactory.create("Windows"))
    dialog.setAttribute(Qt.WidgetAttribute.WA_DontShowOnScreen, True)
    dialog.show()
    qapp.processEvents()
    image = dialog.grab().toImage()
    dialog.close()
    hits = total = 0
    for x in range(0, image.width(), 6):
        for y in range(0, image.height(), 6):
            total += 1
            hits += image.pixelColor(x, y).name() == colour
    return hits / total


@pytest.fixture
def host(qapp):
    dialog = QDialog()
    QVBoxLayout(dialog)
    dialog.setAttribute(Qt.WidgetAttribute.WA_DontShowOnScreen, True)
    return dialog


def test_the_picker_keeps_its_grey_background(host, qapp):
    button = ColorButton(RED)
    host.layout().addWidget(button)
    host.show()
    assert _picker_share_of(RED, button, qapp) < 0.15


def test_an_unscoped_style_would_paint_it(host, qapp):
    """The check above can see the fault: the style the button had."""
    button = ColorButton(RED)
    host.layout().addWidget(button)
    button.setStyleSheet(f"background-color: {RED}; border: 1px solid #888;")
    host.show()
    assert _picker_share_of(RED, button, qapp) > 0.5


def test_the_swatch_style_names_the_button(qapp):
    button = ColorButton(RED)
    sheet = button.styleSheet().strip()
    assert sheet.startswith(f"QPushButton#{ColorButton.OBJECT_NAME} {{")
    assert RED in sheet and button.objectName() == ColorButton.OBJECT_NAME


def test_the_picker_opens_under_the_window(host, qapp, monkeypatch):
    seen = {}

    def get_color(initial, parent, title):
        seen["parent"] = parent
        return QColor("#123456")
    monkeypatch.setattr(QColorDialog, "getColor", staticmethod(get_color))
    button = ColorButton(RED)
    host.layout().addWidget(button)
    button.click()
    assert seen["parent"] is host
    assert button.color == "#123456"


def test_edit_plot_uses_the_same_button(qapp):
    from birds.dialogs import edit_plot_dialog
    assert edit_plot_dialog.ColorButton is ColorButton
