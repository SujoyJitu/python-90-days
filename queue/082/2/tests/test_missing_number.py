import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from missing_number import *

assert missing([1,2,4,5],5) == 3
print("missing number: passed")
