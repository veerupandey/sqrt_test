"""Exercise integer, fractional, and zero inputs to the square-root function."""
import contextlib
import io
import runpy
import sys
from types import ModuleType

parser = ModuleType("docopt")
parser.docopt = lambda *args, **kwargs: {"--n": "25"}
sys.modules["docopt"] = parser
main = runpy.run_path("sqrt.py")["main"]

for number, expected in (("25", "5.0"), ("2.25", "1.5"), ("0", "0.0"), ("-0.0", "-0.0")):
    result = io.StringIO()
    with contextlib.redirect_stdout(result):
        main(number)
    assert result.getvalue().strip() == expected, number

for number in ("-4", "-0.25"):
    error = io.StringIO()
    with contextlib.redirect_stderr(error):
        try:
            main(number)
        except SystemExit as exit:
            assert exit.code == 2
        else:
            raise AssertionError("Negative input must exit with code 2")
    assert "expected a non-negative number" in error.getvalue().lower()
