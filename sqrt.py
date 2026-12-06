# author: Tiffany Timbers
# date: 2020-02-23

"""Calculates and prints the square root of a given number.
Usage: sqrt.py --n=<n>

Options:
--n=<n>    Number for which the square root should be calculated
"""

import math
import sys

from docopt import docopt


def main(number):
    try:
        number = float(number)
    except (TypeError, ValueError, OverflowError):
        print("Error: n must be a finite, non-negative number", file=sys.stderr)
        raise SystemExit(2)

    if not math.isfinite(number) or number < 0:
        print("Error: n must be a finite, non-negative number", file=sys.stderr)
        raise SystemExit(2)

    print(math.sqrt(number))


if __name__ == "__main__":
    opt = docopt(__doc__)
    main(opt["--n"])
