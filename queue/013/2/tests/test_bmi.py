import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from bmi import *

assert bmi(65,1.7) == 22.5
print("bmi: passed")
