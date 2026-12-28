from ptpython.utils import unindent_code


def test_unindent_preserves_short_blank_lines() -> None:
    text = "    x = 1\n\n    if x:\n  \n        print(x)\n"
    assert unindent_code(text) == "x = 1\n\nif x:\n  \n    print(x)\n"


def test_unindent_preserves_crlf() -> None:
    assert unindent_code("    x\r\n\r\n    y") == "x\r\n\r\ny"
