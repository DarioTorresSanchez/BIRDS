"""The window answers its controls after a session is opened.

Reported by Darío: after opening a saved session, the buttons, boxes and
menus of the window did not respond.  The session is read on a worker
thread behind a busy dialog (birds/views/background.py), and on the Mac
the dialog, once closed, handed the focus to no window: the B.I.R.D.S
window stayed inactive and the clicks given to it were lost.  Reading a
session's Parquet tables takes long enough for the dialog to come up
every time, so it happened on every session opened.
"""

from __future__ import annotations

import time
from pathlib import Path

import pandas as pd
from PySide6.QtWidgets import QApplication, QWidget

from birds.views import background


def test_the_focus_goes_back_once_the_busy_dialog_closes(qapp, monkeypatch):
    parent = QWidget()
    seen = []
    monkeypatch.setattr(background, "_wait",
                        lambda p, t, label, worker: worker.join())
    monkeypatch.setattr(background, "give_focus_back", seen.append)

    def slow():
        time.sleep(background.QUICK * 3)
        return 42

    assert background.run_in_background(parent, "Open", "…", slow) == 42
    assert seen == [parent]


def test_a_quick_read_brings_no_dialog_and_leaves_the_focus(qapp,
                                                            monkeypatch):
    seen = []
    monkeypatch.setattr(background, "give_focus_back", seen.append)
    assert background.run_in_background(QWidget(), "Open", "…",
                                        lambda: 7) == 7
    assert seen == []


def test_the_window_is_made_active_again(qapp):
    first, second = QWidget(), QWidget()
    child = QWidget(first)
    for w in (first, second):
        w.resize(200, 100)
        w.show()
    second.activateWindow()
    qapp.processEvents()
    background.give_focus_back(child)
    qapp.processEvents()
    assert QApplication.activeWindow() is first


def test_a_hidden_window_is_left_alone(qapp):
    hidden = QWidget()
    background.give_focus_back(hidden)        # nothing to activate
    background.give_focus_back(None)


def test_opening_a_session_hands_the_window_its_focus(qapp, tmp_path,
                                                      monkeypatch):
    from birds.main_window import BirdsMainWindow
    from birds.session import SessionState, save_session
    path = Path(tmp_path) / "old.birds"
    save_session(path, SessionState(data={"main": pd.DataFrame(
        {"Sample_Name": ["A", "B"], "SiO2": [50.0, 60.0]})}))
    window = BirdsMainWindow()
    seen = []
    monkeypatch.setattr(background, "give_focus_back", seen.append)
    window._load_session_path(path)
    assert window in seen
