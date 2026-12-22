import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from remove_spaces import *

assert remove_spaces("a b  c") == 'abc'
print("remove spaces: passed")
