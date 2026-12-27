from prompt_toolkit.document import Document

from ptpython.signatures import get_signatures_using_jedi


def test_return_annotation_in_docstring() -> None:
    def foo(x: int) -> str:
        """Lorem ipsum."""
        return str(x)

    (signature,) = get_signatures_using_jedi(Document("foo("), locals(), globals())
    assert signature.docstring == "foo(x: int) -> str\n\nLorem ipsum."


def test_unannotated_docstring() -> None:
    def foo(x: int):
        """Lorem ipsum."""
        return x

    (signature,) = get_signatures_using_jedi(Document("foo("), locals(), globals())
    assert signature.docstring == "foo(x: int)\n\nLorem ipsum."


def test_string_annotation_without_docstring() -> None:
    def build() -> "str":
        return ""

    (signature,) = get_signatures_using_jedi(Document("build("), locals(), globals())
    assert signature.docstring == "build() -> str"


def test_method_does_not_pick_up_a_local_function_annotation() -> None:
    def foo() -> str:
        return ""

    class Example:
        def foo(self):
            """Method."""

    example = Example()
    (signature,) = get_signatures_using_jedi(
        Document("example.foo("), locals(), globals()
    )
    assert signature.docstring == "foo()\n\nMethod."
