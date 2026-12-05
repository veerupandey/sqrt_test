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
  number = float(number)
  if number < 0:
    print("Error: expected a non-negative number", file=sys.stderr)
    raise SystemExit(2)
  print(math.sqrt(number))
    

if __name__ == "__main__":
  main(opt["--n"])
