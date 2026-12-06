"""Tests for the square-root input check."""

import contextlib
import io
import runpy
import sys
import types
import unittest
from unittest.mock import patch


# Test the calculation without requiring the optional CLI dependency.
docopt = types.ModuleType("docopt")
docopt.docopt = lambda *_: {"--n": "25"}
with patch.dict(sys.modules, {"docopt": docopt}):
    main = runpy.run_path("sqrt.py")["main"]


class SquareRootTests(unittest.TestCase):
    def test_valid_numbers(self):
        for number, expected in (("25", "5.0"), ("0", "0.0"), ("2.25", "1.5")):
            with self.subTest(number=number):
                stdout = io.StringIO()
                with contextlib.redirect_stdout(stdout):
                    main(number)
                self.assertEqual(stdout.getvalue().strip(), expected)

    def test_invalid_numbers(self):
        for number in ("-4", "NaN", "Infinity", "-Infinity", "bad", "1e999"):
            with self.subTest(number=number):
                stderr, stdout = io.StringIO(), io.StringIO()
                with contextlib.redirect_stderr(stderr), contextlib.redirect_stdout(stdout):
                    with self.assertRaises(SystemExit) as error:
                        main(number)
                self.assertEqual(error.exception.code, 2)
                self.assertTrue(stderr.getvalue().strip())
                self.assertEqual(stdout.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
