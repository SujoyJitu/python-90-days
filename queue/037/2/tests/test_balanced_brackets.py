import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from balanced_brackets import *

assert balanced("{[()]}") == True
print("balanced brackets: passed")
