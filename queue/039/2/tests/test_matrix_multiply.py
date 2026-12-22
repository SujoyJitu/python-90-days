import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from matrix_multiply import *

assert multiply([[1,2],[3,4]],[[5,6],[7,8]]) == [[19, 22], [43, 50]]
print("matrix multiply: passed")
