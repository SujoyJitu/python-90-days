import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from gradient_descent import *

assert minimise(0) == 3.0
print("gradient descent: passed")
