import runpy
from pathlib import Path

MAIN = Path(__file__).resolve().parent.parent / "main.py"


def test_main_prints_greeting(capsys):
    runpy.run_path(str(MAIN), run_name="__main__")

    assert capsys.readouterr().out == "Hello from Python\n"
