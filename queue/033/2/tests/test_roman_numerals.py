import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from roman_numerals import *

assert roman(2026) == 'MMXXVI'
print("roman numerals: passed")
