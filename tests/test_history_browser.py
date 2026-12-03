from __future__ import annotations

import pytest
from prompt_toolkit.application import create_app_session
from prompt_toolkit.document import Document
from prompt_toolkit.input import create_pipe_input
from prompt_toolkit.output import DummyOutput

from ptpython.history_browser import PythonHistory
from ptpython.python_input import PythonInput


@pytest.mark.parametrize(
    ("vi_mode", "keys", "selected"),
    [
        pytest.param(True, "k", "second", id="start-in-vi"),
        pytest.param(False, "\x1bOSk", "second", id="switch-to-vi"),
        pytest.param(True, "\x1bOSk", "third", id="disable-vi-navigation"),
        pytest.param(True, "\x1bOS\x10", "second", id="switch-to-emacs"),
    ],
)
def test_history_navigation_modes(vi_mode: bool, keys: str, selected: str) -> None:
    with create_pipe_input() as pipe_input, create_app_session(
        input=pipe_input, output=DummyOutput()
    ):
        repl = PythonInput(vi_mode=vi_mode)
        for entry in ("first", "second", "third"):
            repl.history.append_string(entry)
        history = PythonHistory(repl, Document())

        pipe_input.send_text(keys + " \r")
        assert history.app.run() == selected
        assert repl.vi_mode == vi_mode
