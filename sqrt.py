# author: Tiffany Timbers
# date: 2020-02-23

"""Calculates and prints the square root of a given number.
Usage: sqrt.py --n=<n>

Options:
--n=<n>    Number for which the square root should be calculated
"""

from docopt import docopt
import math
import sys

opt = docopt(__doc__)

def main(number):
  try:
    number = float(number)
  except (TypeError, ValueError):
    print("Error: number must be a finite, non-negative value", file=sys.stderr)
    raise SystemExit(2)

  if not math.isfinite(number) or number < 0:
    print("Error: number must be a finite, non-negative value", file=sys.stderr)
    raise SystemExit(2)

  print(math.sqrt(number))
    

if __name__ == "__main__":
  main(opt["--n"])
