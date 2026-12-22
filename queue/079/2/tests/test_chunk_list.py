import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from chunk_list import *

assert chunk([1,2,3,4,5],2) == [[1, 2], [3, 4], [5]]
print("chunk list: passed")
