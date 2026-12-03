from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest


@pytest.mark.parametrize(
    ("failure", "error", "expected_value"),
    [
        ("raise ValueError('startup failed')", "ValueError: startup failed", 42),
        ("raise SystemExit(17)", "SystemExit: 17", 42),
        ("raise KeyboardInterrupt", "KeyboardInterrupt", 42),
        ("if", "SyntaxError: invalid syntax", 0),
    ],
)
def test_inspect_script_after_failure(
    tmp_path: Path, failure: str, error: str, expected_value: int
) -> None:
    (tmp_path / "script.py").write_text(f"value = 42\n{failure}\nlate = True\n")
    (tmp_path / "config.py").write_text(
        "def configure(repl):\n    repl.confirm_exit = False\n"
    )
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "ptpython.entry_points.run_ptpython",
            "--history-file",
            "history",
            "-i",
            "script.py",
        ],
        input="print('retained', globals().get('value', 0), 'late' in globals())\n",
        cwd=tmp_path,
        env={
            **os.environ,
            "HOME": str(tmp_path),
            "USERPROFILE": str(tmp_path),
            "XDG_DATA_HOME": str(tmp_path),
            "PTPYTHON_CONFIG_HOME": str(tmp_path),
            "TERM": "dumb",
        },
        text=True,
        capture_output=True,
        timeout=10,
    )

    assert result.returncode == 0, result.stderr
    assert error in result.stderr
    assert 'File "script.py"' in result.stderr
    assert f"retained {expected_value} False" in result.stdout
