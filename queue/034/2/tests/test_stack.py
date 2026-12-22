import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from stack import *

assert demo() == 2
print("stack: passed")
