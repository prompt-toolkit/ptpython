from io import StringIO

from prompt_toolkit.data_structures import Size
from prompt_toolkit.input import DummyInput
from prompt_toolkit.output import ColorDepth
from prompt_toolkit.output.vt100 import Vt100_Output

from ptpython.repl import PythonRepl


def test_repl_output_follows_the_configured_color_depth() -> None:
    terminal = StringIO()
    output = Vt100_Output(
        terminal,
        lambda: Size(rows=24, columns=80),
        term="xterm-256color",
        default_color_depth=ColorDepth.DEPTH_8_BIT,
    )
    repl = PythonRepl(
        input=DummyInput(), output=output, color_depth=ColorDepth.DEPTH_1_BIT
    )
    repl.use_code_colorscheme("monokai")

    repl.run_and_show_expression("'filled'")
    monochrome = terminal.getvalue()
    assert "filled" in monochrome
    assert ";38;5;" not in monochrome

    terminal.seek(0)
    terminal.truncate()
    repl.color_depth = ColorDepth.DEPTH_24_BIT
    repl.run_and_show_expression("'pending'")
    truecolor = terminal.getvalue()
    assert "pending" in truecolor
    assert ";38;2;" in truecolor
