import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from armstrong import *

assert is_armstrong(153) == True
print("armstrong: passed")
