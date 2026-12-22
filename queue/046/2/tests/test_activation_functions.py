import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from activation_functions import *

assert (sigmoid(0),relu(-3)) == (0.5, 0)
print("activation functions: passed")
