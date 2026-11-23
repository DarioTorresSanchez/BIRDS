"""The interface in Spanish.

Requested by Darío, for users across Latin America: Data → Language /
Idioma → Español puts the interface in Spanish from the next start.
These tests build the whole window in Spanish and fail on any text of
the interface left in English -- so a new control needs its Spanish to
pass -- while what is English on purpose stays English: diagram names
and titles, references, notation, and the user's own column and group
names.  The tests run in English; the Spanish ones install it and
take it off again.
"""

from __future__ import annotations

import ast
import re
import string
from pathlib import Path

import pytest
from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QAbstractButton,
    QComboBox,
    QGroupBox,
    QLabel,
    QLineEdit,
    QMenu,
    QMessageBox,
    QTabWidget,
    QWidget,
)

from birds import i18n
from birds.i18n.es import CATALOGUE

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def spanish(qapp):
    i18n.install(qapp, "es")
    yield
    i18n.uninstall(qapp)


def _fields(text: str) -> list:
    return sorted(name for _, name, _, _ in string.Formatter().parse(text)
                  if name is not None)


# ---------------------------------------------------------------------------
# The catalogue
# ---------------------------------------------------------------------------

def test_the_interface_is_english_unless_asked():
    assert i18n.active() == "en"
    assert i18n.tr("Help") == "Help"


def test_no_string_is_translated_twice():
    tree = ast.parse((ROOT / "birds" / "i18n" / "es.py").read_text(
        encoding="utf-8"))
    table = next(n.value for n in ast.walk(tree) if isinstance(n, ast.Assign)
                 and n.targets[0].id == "CATALOGUE")
    keys = [ast.literal_eval(k) for k in table.keys]
    assert len(keys) == len(set(keys))


@pytest.mark.parametrize("key", sorted(k for k in CATALOGUE if "{" in k))
def test_a_template_keeps_its_fields(key):
    """The program fills the Spanish with the English's fields: one
    missing, or misspelt, is a KeyError the user would see."""
    assert _fields(CATALOGUE[key]) == _fields(key)


def test_the_menus_keep_one_shortcut_letter_each():
    menus = [k for k in CATALOGUE if k.startswith("&")]
    letters = []
    for key in menus:
        value = CATALOGUE[key]
        assert value.count("&") == 1, value
        letters.append(value[value.index("&") + 1].lower())
    assert len(letters) == len(set(letters))


# ---------------------------------------------------------------------------
# The window, in Spanish
# ---------------------------------------------------------------------------

def _texts(root: QWidget) -> set:
    found = set()

    def add(text):
        if text and text.strip() and any(c.isalpha() for c in text):
            found.add(text)
    for w in [root, *root.findChildren(QWidget)]:
        w.ensurePolished()
        if isinstance(w, (QLabel, QAbstractButton)):
            add(w.text())
        if isinstance(w, QGroupBox):
            add(w.title())
        if isinstance(w, QLineEdit):
            add(w.placeholderText())
        if isinstance(w, QTabWidget):
            for i in range(w.count()):
                add(w.tabText(i))
        if isinstance(w, QComboBox):
            for i in range(w.count()):
                if w.itemData(i) is not None:
                    add(w.itemText(i))
        if isinstance(w, QMenu):
            add(w.title())
            i18n.translate_actions(w)
        add(w.windowTitle())
        add(w.toolTip())
    for action in root.findChildren(QAction):
        add(action.text())
    return found


def _english_on_purpose(df) -> set:
    """Names that stay as they are in either language."""
    from birds.diagrams.catalog import (
        CLASSIFICATION_PLUTONIC, CLASSIFICATION_VOLCANIC,
        TECTONIC_PLUTONIC, TECTONIC_VOLCANIC)
    from birds.diagrams.registry import _REGISTRY
    from birds.views.petrography import _PETROGRAPHY_CATALOG
    keep = {"LaTeX (booktabs)", "Markdown", "English", "Español"}
    keep |= {str(c) for c in df.columns}
    keep |= {"Group 1", "Group 2"}          # the default group names
    keep |= {str(v) for v in df["Group"].unique()}
    for entries in (CLASSIFICATION_VOLCANIC, CLASSIFICATION_PLUTONIC):
        keep |= {label for label, _ in entries}
    for table in (TECTONIC_VOLCANIC, TECTONIC_PLUTONIC):
        for entries in table.values():
            keep |= {label for label, _ in entries}
            keep |= {label.replace("&", "&&") for label, _ in entries}
    keep |= {label for label, _ in _PETROGRAPHY_CATALOG}
    for diagram in _REGISTRY.values():
        keep |= {getattr(diagram, "title", "") or "",
                 getattr(diagram, "citation", "") or ""}
    return keep


_WORD = re.compile(r"[^\W\d_]{4,}")


def _still_english(texts: set, keep: set) -> list:
    """The texts with a word neither the Spanish catalogue nor a name
    kept in English has.  Word by word, so a template filled in -- "12
    de 12 filas", "Descriptiva (162 variables)" -- reads as Spanish, and
    a sentence left in English does not."""
    vocabulary = {w.lower() for text in [*CATALOGUE.values(), *keep]
                  for w in _WORD.findall(re.sub(r"<[^>]+>", " ", text))}

    def on_purpose(text):
        if text in keep:
            return True
        # a diagram or a reference: it carries a year
        if re.search(r"\b(1[89]\d\d|20\d\d)\b", text):
            return True
        # a file name: the recent sessions
        if re.fullmatch(r"[^\s/\\]+\.(birds|birdstyle|xlsx|csv)", text):
            return True
        # a column, of the user's or computed (norm_Q, Mg#_FeOt...)
        if re.fullmatch(r"[\w#*/()+-]+", text) and "_" in text:
            return True
        words = _WORD.findall(re.sub(r"<[^>]+>", " ", text))
        return all(w.lower() in vocabulary for w in words)
    return sorted(t for t in texts if not on_purpose(t))


@pytest.fixture
def window(spanish, qapp, full_df):
    from birds.main_window import BirdsMainWindow
    w = BirdsMainWindow()
    w.data.df = full_df.copy()
    w.style.group_columns = ["Group"]
    w.on_dataset_replaced()
    for mode in ("individual", "paired"):
        w._open_bivariate(mode)
    for mode in ("ree", "multielement"):
        w._open_spider(mode)
    w._open_statistics()
    w._open_map()
    w._open_norm()
    w._open_isotopes("sr_nd")
    for family in ("volcanic", "plutonic"):
        w._open_classification_family(family)
    w._open_tectonic("pearce2008_thyb_nbyb", "volcanic", "Mafic")
    w._open_petrography("streckeisen_qapf_plutonic")
    w.stack.setCurrentWidget(w.data_table)
    qapp.processEvents()
    return w


def test_the_menus_read_in_spanish(window):
    titles = [a.text() for a in window.menuBar().actions()]
    assert titles[:3] == ["&Datos", "&Mapa", "&Petrografía"]
    assert "&Estadística y anomalías" in titles


def test_no_text_of_the_window_is_left_in_english(window, full_df):
    left = _still_english(_texts(window), _english_on_purpose(full_df))
    assert not left, "\n".join(left)


def test_no_text_of_the_dialogs_is_left_in_english(window, full_df):
    from birds.dialogs.detection_limits_dialog import DetectionLimitsDialog
    from birds.dialogs.edit_plot_dialog import EditPlotDialog
    from birds.dialogs.export_plot_dialog import ExportPlotDialog
    from birds.dialogs.import_dialog import ImportDialog
    from birds.dialogs.preprocess_dialog import PreprocessDialog
    from birds.dialogs.references_dialog import ReferencesDialog
    from birds.dialogs.save_file_dialog import SaveStatisticsDialog
    from birds.dialogs.line_dialog import LineDialog
    from birds.coordinates import categorical, ternary
    keep = _english_on_purpose(full_df)
    for dialog in (EditPlotDialog(window.style, full_df), ExportPlotDialog(),
                   ImportDialog(), PreprocessDialog(window.data),
                   ReferencesDialog(), SaveStatisticsDialog(),
                   DetectionLimitsDialog(window.data),
                   LineDialog([("", ternary(("A", "F", "M")))]),
                   LineDialog([("Panel 1", categorical(["La", "Ce"])),
                               ("Panel 2", categorical(["La", "Ce"]))])):
        left = _still_english(_texts(dialog), keep)
        assert not left, (type(dialog).__name__, left)


def test_the_counter_and_the_status_line_read_in_spanish(window, qapp):
    window._open_classification_family("volcanic")
    window.classification.update_plot()
    qapp.processEvents()
    tally = window.classification.count_label.text()
    assert "graficadas" in tally and "muestras" in tally


def test_the_filter_lines_read_in_spanish(window, full_df, qapp):
    """The rock-type and SiO₂ filters say what they kept and dropped."""
    df = full_df.copy()
    df["Rock_Type"] = ["Volcanic"] * (len(df) - 1) + [None]
    window.data.df = df
    window.on_dataset_replaced()
    window._open_classification_family("volcanic")
    window.classification.update_plot()
    window._open_tectonic("verma_2006_basic", "volcanic", "Mafic")
    window.tectonic.update_plot()
    qapp.processEvents()
    lines = {window.classification.rock_type_status.text(),
             window.tectonic.rock_type_status.text(),
             window.tectonic.composition_status.text()}
    assert all("conservadas" in line for line in lines), lines
    assert any("1 vacías" in line for line in lines), lines
    assert any("básicas + ultrabásicas" in line for line in lines), lines
    assert not _still_english(lines, _english_on_purpose(df))
    window.tectonic.composition_filter_chk.setChecked(False)
    window.tectonic.update_plot()
    line = window.tectonic.composition_status.text()
    assert line.startswith("<b>Filtro desactivado.</b>"), line


def test_the_limit_messages_read_in_spanish(window, qapp):
    """What the limits box says when a bound cannot be drawn."""
    window._open_classification_family("volcanic")
    view = window.classification
    window.stack.setCurrentWidget(view)
    view.frame_grp.x_min.setText("70")
    view.frame_grp.x_max.setText("40")
    view.update_plot()
    assert view.frame_grp.note.text() == \
        "X: el mínimo debe ser menor que el máximo."
    assert view.frame_grp.text_size.specialValueText().startswith("Auto (")


def test_the_plots_work_in_spanish(window, qapp):
    """Translation is display only: what the program reads -- a legend
    location, an export format, a group name -- is untouched."""
    for view in (window.bivariate, window.spider, window.tectonic,
                 window.classification, window.isotopes):
        window.stack.setCurrentWidget(view)
        view.update_plot()
    window.statistics.refresh()
    qapp.processEvents()
    assert window.classification.legend_location.currentText() == "best"
    from birds.dialogs.export_plot_dialog import ExportPlotDialog
    dialog = ExportPlotDialog()
    codes = [dialog.format_combo.itemData(i)
             for i in range(dialog.format_combo.count())]
    assert codes == ["pdf", "png", "jpg", "svg", "eps"]
    assert dialog.format_combo.itemText(0).startswith("PDF (.pdf) — vectorial")


# ---------------------------------------------------------------------------
# Sessions cross languages
# ---------------------------------------------------------------------------

def _transform_combo():
    c = QComboBox()
    c.addItem("Logarithm — concentrations", "log")
    c.addItem("None — krige the values as they are", "none")
    return c


def test_a_session_saved_in_spanish_opens_in_english(qapp):
    from birds.widget_state import combo_state, restore_combo
    i18n.install(qapp, "es")
    try:
        c = _transform_combo()
        c.setCurrentIndex(1)
        assert c.currentText().startswith("Ninguna")
        state = combo_state(c)
    finally:
        i18n.uninstall(qapp)
    english = _transform_combo()
    restore_combo(english, state)
    assert english.currentData() == "none"


def test_a_session_saved_in_english_opens_in_spanish(qapp):
    from birds.widget_state import restore_combo
    old = {"text": "None — krige the values as they are", "index": 1}
    i18n.install(qapp, "es")
    try:
        c = _transform_combo()
        restore_combo(c, old)
        assert c.currentData() == "none"
    finally:
        i18n.uninstall(qapp)


# ---------------------------------------------------------------------------
# Choosing, installing, taking off
# ---------------------------------------------------------------------------

def test_taking_spanish_off_leaves_qt_as_it_was(qapp):
    original = QLabel.setText
    i18n.install(qapp, "es")
    label = QLabel()
    label.setText("Help")
    assert label.text() == "Ayuda"
    i18n.uninstall(qapp)
    assert QLabel.setText is original
    label.setText("Help")
    assert label.text() == "Help"
    assert i18n.active() == "en"


def test_the_language_menu_remembers_the_choice(qapp, monkeypatch):
    from birds.main_window import BirdsMainWindow
    shown = []
    monkeypatch.setattr(QMessageBox, "information",
                        staticmethod(lambda *a, **k: shown.append(a[2])))
    w = BirdsMainWindow()
    assert set(w.language_actions) == {"en", "es"}
    assert w.language_actions["en"].isChecked()
    try:
        w.language_actions["es"].trigger()
        assert i18n.saved_language() == "es"
        assert shown and "Español" in shown[0]
        assert i18n.active() == "en"          # from the next start
    finally:
        i18n.save_language("en")


def test_the_program_installs_the_language_before_its_window():
    main = (ROOT / "main.py").read_text(encoding="utf-8")
    assert main.index("i18n.install(app)") < main.index("BirdsMainWindow()")
