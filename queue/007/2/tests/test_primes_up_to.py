import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from primes_up_to import *

assert primes(50) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
print("primes up to: passed")
