import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from softmax import *

assert softmax([1,2,3]) == [0.09003057317038046, 0.24472847105479764, 0.6652409557748218]
print("softmax: passed")
