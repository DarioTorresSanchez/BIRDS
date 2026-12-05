"""Take the README's screenshots from the real window, with no data loaded.

    python3 docs/make_screenshots.py [--full DIR]

Each language runs in a process of its own (the Spanish interface is
installed before any window is built, as at start-up), under a
throwaway HOME, so the user's settings, recent sessions and autosave
are not touched.  The window is drawn off-screen (WA_DontShowOnScreen)
on a 2x display, with the menu bar inside it rather than in the macOS
one; open menus are drawn onto the shot where they would drop down.

docs/screenshots/ gets each shot scaled for the README and reduced to
256 colours; --full DIR keeps the full-resolution PNGs as well.  Must
run on a machine with a 2x (Retina) screen: on a 1x one the shots come
out at half the resolution.
"""

from __future__ import annotations

import argparse
import io
import os
import site
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README_DIR = ROOT / "docs" / "screenshots"
sys.path.insert(0, str(ROOT))

#: name: (language, window size in points, README scale of the 2x shot)
SHOTS = {
    "tectonic_menu": ("en", (1440, 900), 0.6111),
    "tas": ("en", (1440, 900), 0.5),
    "vermeesch_na_nb_sr": ("en", (1440, 900), 0.5),
    "references": ("en", (1000, 760), 0.64),
    "interface_es": ("es", (1440, 900), 0.5),
}


# ---------------------------------------------------------------- worker
def _wait(app, seconds: float) -> None:
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        app.processEvents()
        time.sleep(0.02)


def _retina(app):
    screens = sorted(app.screens(), key=lambda s: -s.devicePixelRatio())
    return screens[0]


def _drop_menus(app, window, chain):
    """Draw *chain* -- [(menu, action to highlight), ...], the first a
    menu-bar menu -- onto a grab of *window*, each opening beside the
    action that opens it."""
    from PySide6.QtCore import QPoint, QRect, Qt
    from PySide6.QtGui import QColor, QPainter

    shot = window.grab()
    painter = QPainter(shot)
    bar = window.menuBar()
    first, _ = chain[0]
    rect = bar.actionGeometry(first.menuAction())
    at = bar.mapTo(window, rect.bottomLeft() + QPoint(0, 1))
    for menu, action in chain:
        menu.setAttribute(Qt.WidgetAttribute.WA_DontShowOnScreen)
        menu.popup(window.mapToGlobal(at))
        if action is not None:
            menu.setActiveAction(action)
        _wait(app, 0.3)
        picture = menu.grab()
        size = menu.size()
        for spread, alpha in ((6, 10), (4, 16), (2, 26)):
            painter.fillRect(QRect(at.x() + spread // 2, at.y() + spread,
                                   size.width(), size.height()),
                             QColor(0, 0, 0, alpha))
        painter.drawPixmap(at, picture)
        if action is not None:
            row = menu.actionGeometry(action)
            at = QPoint(at.x() + size.width() - 2, at.y() + row.top() - 4)
    painter.end()
    for menu, _ in chain:
        menu.hide()
    return shot


def _submenu(parent, title: str):
    from PySide6.QtWidgets import QMenu
    for menu in parent.findChildren(QMenu):
        if menu.title().replace("&", "") == title:
            return menu
    raise LookupError(title)


def _scroll_to(view, widget) -> None:
    """Scroll the panel holding *widget* to bring it up, the panel
    starting at a section's top -- *widget*'s own, or the nearest one
    above it the panel can scroll to -- rather than through a row."""
    from PySide6.QtCore import QPoint
    from PySide6.QtWidgets import QScrollArea
    for area in view.findChildren(QScrollArea):
        inner = area.widget()
        if inner is None or not inner.isAncestorOf(widget):
            continue
        bar = area.verticalScrollBar()
        layout = widget.parentWidget().layout()
        for index in range(layout.indexOf(widget), -1, -1):
            section = layout.itemAt(index).widget()
            if section is None:
                continue
            top = section.mapTo(inner, QPoint(0, 0)).y() - 8
            if top <= bar.maximum():
                bar.setValue(max(0, top))
                return
        bar.setValue(0)
        return
    raise LookupError("no scroll area holds the widget")


def _save(pixmap, name: str, scale: float, full_dir) -> None:
    from PIL import Image
    from PySide6.QtCore import QBuffer, QIODevice

    def png(image) -> bytes:
        buffer = QBuffer()
        buffer.open(QIODevice.OpenModeFlag.WriteOnly)
        image.save(buffer, "PNG")
        return bytes(buffer.data())

    if pixmap.devicePixelRatio() != 2:
        raise SystemExit(f"{name}: taken at {pixmap.devicePixelRatio()}x, "
                         "not 2x -- is a Retina screen connected?")
    raw = Image.open(io.BytesIO(png(pixmap.toImage()))).convert("RGB")
    if full_dir:
        raw.save(Path(full_dir) / f"BIRDS_{name}.png", optimize=True)
    size = (round(raw.width * scale), round(raw.height * scale))
    small = raw.resize(size, Image.Resampling.LANCZOS)
    small.quantize(256).save(README_DIR / f"{name}.png", optimize=True)
    print(f"{name}: {raw.size} -> {size}")


def worker(language: str, names, full_dir) -> None:
    from PySide6.QtCore import QCoreApplication, QRect, Qt
    from PySide6.QtWidgets import QApplication

    QCoreApplication.setAttribute(
        Qt.ApplicationAttribute.AA_DontUseNativeMenuBar)
    app = QApplication(sys.argv[:1])
    app.setApplicationName("B.I.R.D.S")
    app.setOrganizationName("B.I.R.D.S")

    from birds import i18n
    i18n.install(app, language)
    from birds.main_window import BirdsMainWindow

    # A window takes the scale of the screen it is created on: placed
    # there before it is shown, not moved there after.
    screen = _retina(app)
    origin = screen.geometry().topLeft()
    window = BirdsMainWindow()
    window.setAttribute(Qt.WidgetAttribute.WA_DontShowOnScreen)

    def place(size) -> None:
        window.setGeometry(QRect(origin.x(), origin.y(), *size))
        _wait(app, 0.8)

    place(SHOTS[names[0]][1])
    window.create()
    window.windowHandle().setScreen(screen)
    window.show()
    _wait(app, 0.8)
    for name in names:
        _, size, scale = SHOTS[name]
        if name == "references":
            from birds.dialogs.references_dialog import ReferencesDialog
            dialog = ReferencesDialog(window)
            dialog.setAttribute(Qt.WidgetAttribute.WA_DontShowOnScreen)
            dialog.setGeometry(QRect(origin.x(), origin.y(), *size))
            dialog.show()
            _wait(app, 1.0)
            _save(dialog.grab(), name, scale, full_dir)
            dialog.hide()
            continue
        place(size)
        if name == "tas":
            window._open_classification_family("volcanic")
        elif name == "vermeesch_na_nb_sr":
            window._open_tectonic("vermeesch_NaNbSr", "volcanic", "Mafic")
        elif name == "tectonic_menu":
            window._open_tectonic("pearce2008_thyb_nbyb", "volcanic",
                                  "Mafic")
        elif name == "interface_es":
            window._open_tectonic("pearce1984_YNb", "plutonic", "Acid")
        _wait(app, 2.0)
        if name == "tectonic_menu":
            bar = window.menuBar()
            tectonic = _submenu(bar, "Tectonic diagrams")
            volcanic = _submenu(tectonic, "Volcanic")
            mafic = _submenu(volcanic, "Mafic")
            shot = _drop_menus(app, window, [
                (tectonic, volcanic.menuAction()),
                (volcanic, mafic.menuAction()),
                (mafic, None),
            ])
            _save(shot, name, scale, full_dir)
            continue
        if name == "interface_es":
            view = window.tectonic
            frame = view.frame_grp
            frame.plain_chk.setChecked(True)
            frame.ticks_combo.setCurrentIndex(
                frame.ticks_combo.findData("both"))
            _wait(app, 1.5)
            _scroll_to(view, frame)
            _wait(app, 0.5)
        _save(window.grab(), name, scale, full_dir)
    # Not close(): a session changed by the shots asks whether to
    # discard it, in a modal dialog nobody is there to answer.
    window.hide()


# ------------------------------------------------------------------ main
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--full", help="also keep the full-size PNGs here")
    parser.add_argument("--worker", help=argparse.SUPPRESS)
    parser.add_argument("names", nargs="*", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.worker:
        worker(args.worker, args.names, args.full)
        return 0

    README_DIR.mkdir(parents=True, exist_ok=True)
    if args.full:
        Path(args.full).mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="birds-shots-") as home:
        # The user's site-packages stay where they are, under the real
        # HOME: PySide6 may be installed there.
        env = dict(os.environ, HOME=home, PYTHONUSERBASE=site.getuserbase())
        env.pop("QT_QPA_PLATFORM", None)
        for language in ("en", "es"):
            names = [n for n, (lang, _, _) in SHOTS.items()
                     if lang == language]
            command = [sys.executable, str(Path(__file__).resolve()),
                       "--worker", language, *names]
            if args.full:
                command[2:2] = ["--full", str(Path(args.full).resolve())]
            subprocess.run(command, env=env, cwd=ROOT, check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
