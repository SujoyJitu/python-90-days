import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from remove_duplicates import *

assert unique([1,2,2,3,1]) == [1, 2, 3]
print("remove duplicates: passed")
