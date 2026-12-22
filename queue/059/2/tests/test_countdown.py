import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from countdown import *

assert countdown(5) == [5, 4, 3, 2, 1, 'Go!']
print("countdown: passed")
