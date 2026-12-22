import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from matrix_add import *

assert add([[1,2],[3,4]],[[5,6],[7,8]]) == [[6, 8], [10, 12]]
print("matrix add: passed")
