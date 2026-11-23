"""The interface in Spanish -- or in English.

B.I.R.D.S is written in English.  *Data → Language / Idioma → Español*
puts the interface -- menus, buttons, labels, tips, dialogs, messages,
the sample counter -- in Spanish from the next start.  What the diagrams
draw stays English: titles, axis labels, field names and citations go
into figures for journals that publish in English.

Rather than wrapping each of the program's strings in a call, the
translation is applied where Qt receives text.  ``es.CATALOGUE`` maps
each English string to its Spanish.  :func:`install` patches the Qt
setters the program calls (``QLabel.setText``, ``QAbstractButton.setText``,
``QWidget.setToolTip``, ``QMessageBox.information``…), so text set once a
widget exists is translated as it is set; and an application event
filter translates, as each widget is first polished, the text it was
built with -- a constructor's text reaches Qt without a setter.  Qt's
own dialogs and buttons (OK, Cancel, the file and colour pickers) take
Qt's Spanish translation.

Text the program builds from numbers or names (the sample counter,
status messages) is written as a template and passed through
:func:`tr` before it is filled in: ``tr("{n} filtered").format(n=3)``.

Only combo-box entries that carry data are translated: those are the
ones the program reads by their data, and a session stores that data,
so a session saved in one language opens in the other.  An entry read
by its text -- a matplotlib legend location, a column name -- is left
as it is.
"""

from __future__ import annotations

from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

#: The interface languages, by code, under their own names.
LANGUAGES: Dict[str, str] = {"en": "English", "es": "Español"}
DEFAULT = "en"
SETTINGS_KEY = "interface/language"

_active = DEFAULT
_catalogue: Dict[str, str] = {}
# (class, attribute, original, whether the class itself defined it)
_patched: List[Tuple[type, str, object, bool]] = []
_filter = None
_qt_translators: list = []


# ---------------------------------------------------------------------------
# The public API
# ---------------------------------------------------------------------------

def tr(text: str) -> str:
    """*text* in the interface language: its Spanish when the interface
    is Spanish and the catalogue has it, else *text* itself."""
    if _active == DEFAULT or not isinstance(text, str) or not text:
        return text
    return _catalogue.get(text, text)


def active() -> str:
    """The language the interface is in now."""
    return _active


def _settings():
    from PySide6.QtCore import QSettings
    # The format and scope the main window keeps its settings in, so the
    # tests' sandbox (an INI file) holds this too.
    return QSettings(QSettings.defaultFormat(), QSettings.Scope.UserScope,
                     "BIRDS", "BIRDS")


def saved_language() -> str:
    """The language picked in *Data → Language*, or English."""
    value = _settings().value(SETTINGS_KEY, DEFAULT)
    return value if value in LANGUAGES else DEFAULT


def save_language(code: str) -> None:
    """Remember *code* for the next start."""
    if code not in LANGUAGES:
        raise ValueError(f"unknown language: {code!r}")
    _settings().setValue(SETTINGS_KEY, code)


def install(app, language: Optional[str] = None) -> str:
    """Put the interface in *language* -- by default the saved one --
    and return the language it is in.  Call it once the application
    exists and before any window is built."""
    global _active, _filter
    language = language or saved_language()
    if language == DEFAULT or language == _active:
        return _active
    from . import es
    _catalogue.clear()
    _catalogue.update(es.CATALOGUE)
    _active = language
    _install_qt_translations(app, language)
    _patch_setters()
    _filter = _PolishTranslator()
    app.installEventFilter(_filter)
    return _active


def uninstall(app) -> None:
    """Back to English: the setters as Qt made them, no filter, no Qt
    translation.  For the tests, which run in English."""
    global _active, _filter
    for cls, name, original, owned in reversed(_patched):
        if owned:
            setattr(cls, name, original)
        else:
            delattr(cls, name)
    _patched.clear()
    if _filter is not None:
        app.removeEventFilter(_filter)
        _filter = None
    for translator in _qt_translators:
        app.removeTranslator(translator)
    _qt_translators.clear()
    _catalogue.clear()
    _active = DEFAULT


# ---------------------------------------------------------------------------
# Qt's own strings
# ---------------------------------------------------------------------------

def _qt_translation_dirs() -> List[str]:
    from PySide6.QtCore import QLibraryInfo
    dirs = [QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath)]
    try:
        import PySide6
        dirs.append(str(Path(PySide6.__file__).resolve().parent
                        / "Qt" / "translations"))
    except Exception:                                    # noqa: BLE001
        pass
    return dirs


def _install_qt_translations(app, language: str) -> None:
    from PySide6.QtCore import QTranslator
    for directory in _qt_translation_dirs():
        translator = QTranslator(app)
        if translator.load(f"qtbase_{language}", directory):
            app.installTranslator(translator)
            _qt_translators.append(translator)
            return


# ---------------------------------------------------------------------------
# Text set once a widget exists: the setters
# ---------------------------------------------------------------------------

def _translating(indices, original, *, static: bool = False) -> Callable:
    """*original* with its positional arguments at *indices* translated
    when they are strings (or lists of strings)."""
    def convert(args):
        args = list(args)
        for i in indices:
            if i < len(args):
                value = args[i]
                if isinstance(value, str):
                    args[i] = tr(value)
                elif isinstance(value, (list, tuple)) and all(
                        isinstance(v, str) for v in value):
                    args[i] = [tr(v) for v in value]
        return args

    if static:
        def wrapper(*args, **kwargs):
            return original(*convert(args), **kwargs)
        return staticmethod(wrapper)

    def method(self, *args, **kwargs):
        return original(self, *convert(args), **kwargs)
    return method


def _add_item(original) -> Callable:
    """``QComboBox.addItem``: the text of an entry given data -- an entry
    the program reads by its data -- is translated; one without is not."""
    def method(self, *args, **kwargs):
        args = list(args)
        if (len(args) >= 2 and isinstance(args[0], str)) or (
                "userData" in kwargs and args and isinstance(args[0], str)):
            args[0] = tr(args[0])
        return original(self, *args, **kwargs)
    return method


def _patch(cls, name: str, make: Callable) -> None:
    owned = name in cls.__dict__
    original = getattr(cls, name)
    _patched.append((cls, name, cls.__dict__[name] if owned else original,
                     owned))
    setattr(cls, name, make(original))


def _patch_setters() -> None:
    from PySide6.QtGui import QAction
    from PySide6.QtWidgets import (
        QAbstractButton, QColorDialog, QComboBox, QFileDialog, QGroupBox,
        QLabel, QLineEdit, QMenu, QMenuBar, QMessageBox, QProgressDialog,
        QStatusBar, QTabWidget, QTableWidget, QTreeWidget, QWidget,
    )
    first = lambda original: _translating((0,), original)    # noqa: E731
    for cls, name in ((QLabel, "setText"), (QAbstractButton, "setText"),
                      (QGroupBox, "setTitle"), (QWidget, "setToolTip"),
                      (QWidget, "setWindowTitle"), (QWidget, "setStatusTip"),
                      (QLineEdit, "setPlaceholderText"),
                      (QAction, "setText"), (QAction, "setToolTip"),
                      (QAction, "setStatusTip"), (QMenu, "setTitle"),
                      (QMenu, "addMenu"), (QMenuBar, "addMenu"),
                      (QStatusBar, "showMessage"),
                      (QProgressDialog, "setLabelText"),
                      (QMessageBox, "setText"),
                      (QMessageBox, "setInformativeText"),
                      (QTableWidget, "setHorizontalHeaderLabels"),
                      (QTreeWidget, "setHeaderLabels")):
        _patch(cls, name, first)
    _patch(QTabWidget, "addTab", lambda o: _translating((1,), o))
    _patch(QTabWidget, "setTabText", lambda o: _translating((1,), o))
    _patch(QTabWidget, "insertTab", lambda o: _translating((2,), o))
    _patch(QComboBox, "addItem", _add_item)
    for name in ("information", "warning", "critical", "question", "about"):
        _patch(QMessageBox, name,
               lambda o: _translating((1, 2), o, static=True))
    for name in ("getSaveFileName", "getOpenFileName", "getExistingDirectory"):
        _patch(QFileDialog, name,
               lambda o: _translating((1,), o, static=True))
    # The colour picker's title: getColor(initial, parent, title).
    _patch(QColorDialog, "getColor",
           lambda o: _translating((2,), o, static=True))


# ---------------------------------------------------------------------------
# Text a widget was built with: the polish filter
# ---------------------------------------------------------------------------

def translate_widget(widget) -> None:
    """Translate the text *widget* shows now: its own, its tip, a tab
    bar's tabs, a combo box's data entries, the actions it holds."""
    from PySide6.QtWidgets import (
        QAbstractButton, QComboBox, QGroupBox, QLabel, QLineEdit,
        QTabWidget,
    )
    if isinstance(widget, (QLabel, QAbstractButton)):
        widget.setText(widget.text())
    if isinstance(widget, QGroupBox):
        widget.setTitle(widget.title())
    if isinstance(widget, QLineEdit):
        widget.setPlaceholderText(widget.placeholderText())
    if isinstance(widget, QTabWidget):
        for i in range(widget.count()):
            widget.setTabText(i, widget.tabText(i))
    if isinstance(widget, QComboBox):
        for i in range(widget.count()):
            if widget.itemData(i) is not None:
                widget.setItemText(i, tr(widget.itemText(i)))
    if widget.toolTip():
        widget.setToolTip(widget.toolTip())
    # A toolbar's name is its window title, though it is not a window.
    if widget.windowTitle():
        widget.setWindowTitle(widget.windowTitle())
    translate_actions(widget)


def translate_actions(widget) -> None:
    """The actions *widget* holds -- a menu's entries, a toolbar's."""
    for action in widget.actions():
        if action.text():
            action.setText(action.text())
        if action.toolTip():
            action.setToolTip(action.toolTip())
        if action.statusTip():
            action.setStatusTip(action.statusTip())


def _make_filter():
    from PySide6.QtCore import QEvent, QObject
    from PySide6.QtWidgets import QMenu, QWidget

    polish, show = QEvent.Type.Polish, QEvent.Type.Show

    class PolishTranslator(QObject):
        """Translates each widget as it is first polished, and a menu's
        entries each time it opens -- an entry can be added later."""

        def eventFilter(self, obj, event):           # noqa: N802 (Qt)
            kind = event.type()
            if kind == polish and isinstance(obj, QWidget):
                translate_widget(obj)
            elif kind == show and isinstance(obj, QMenu):
                translate_actions(obj)
            return False

    return PolishTranslator()


def _PolishTranslator():                              # noqa: N802
    return _make_filter()
