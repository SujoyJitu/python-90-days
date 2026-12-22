import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from grade import *

assert grade(72) == 'B'
print("grade: passed")
