import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from queue_ds import *

assert serve(["A","B","C"]) == ['A', 'B', 'C']
print("queue ds: passed")
