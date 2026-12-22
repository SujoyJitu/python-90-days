import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from leap_year import *

assert is_leap(2028) == True
print("leap year: passed")
