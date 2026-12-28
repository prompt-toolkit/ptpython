import asyncio

from prompt_toolkit.application.current import set_app
from prompt_toolkit.formatted_text import FormattedText
from prompt_toolkit.input import create_pipe_input
from prompt_toolkit.output import DummyOutput
from prompt_toolkit.output.base import Size

from ptpython.prompt_style import ClassicPrompt
from ptpython.python_input import PythonInput


class MultilinePrompt(ClassicPrompt):
    def in_prompt(self) -> FormattedText:
        return FormattedText(
            [
                ("class:prompt", "Python session\n"),
                ("class:prompt", ">>> "),
            ]
        )


class TerminalOutput(DummyOutput):
    def get_size(self) -> Size:
        return Size(rows=20, columns=80)


def test_multiline_prompt_places_input_after_the_last_line() -> None:
    async def render_prompt() -> None:
        with create_pipe_input() as pipe:
            python_input = PythonInput(input=pipe, output=TerminalOutput())
            python_input.all_prompt_styles["multiline"] = MultilinePrompt()
            python_input.prompt_style = "multiline"
            app = python_input.app
            with set_app(app):
                app.renderer.render(app, app.layout)
            screen = app.renderer.last_rendered_screen
            assert screen is not None
            assert (
                "".join(screen.data_buffer[0][x].char for x in range(14))
                == "Python session"
            )
            assert "".join(screen.data_buffer[1][x].char for x in range(4)) == ">>> "
            cursor = screen.get_cursor_position(app.layout.current_window)
            assert (cursor.x, cursor.y) == (4, 1)

    asyncio.run(render_prompt())
