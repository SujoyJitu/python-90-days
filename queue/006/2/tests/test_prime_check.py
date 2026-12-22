import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from prime_check import *

assert is_prime(29) == True
print("prime check: passed")
