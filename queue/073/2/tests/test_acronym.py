import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from acronym import *

assert acronym("artificial intelligence") == 'AI'
print("acronym: passed")
