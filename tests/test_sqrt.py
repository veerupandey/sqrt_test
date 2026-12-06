import contextlib
import io
import runpy
import sys
import types
import unittest
from unittest.mock import patch


docopt = types.ModuleType("docopt")
docopt.docopt = lambda *_: {"--n": "25"}
with patch.dict(sys.modules, {"docopt": docopt}):
    main = runpy.run_path("sqrt.py")["main"]


class SqrtInputTests(unittest.TestCase):
    def test_valid_inputs(self):
        for number, expected in (("25", "5.0"), ("0", "0.0"), ("2.25", "1.5")):
            with self.subTest(number=number), contextlib.redirect_stdout(io.StringIO()) as stdout:
                main(number)
                self.assertEqual(stdout.getvalue().strip(), expected)

    def test_invalid_inputs(self):
        for number in ("-4", "NaN", "Infinity", "-Infinity", "bad"):
            with self.subTest(number=number):
                stdout, stderr = io.StringIO(), io.StringIO()
                with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                    with self.assertRaises(SystemExit) as error:
                        main(number)
                self.assertEqual(error.exception.code, 2)
                self.assertTrue(stderr.getvalue().strip())
                self.assertEqual(stdout.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
