import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from character_frequency import *

assert frequency("banana") == {'b': 1, 'a': 3, 'n': 2}
print("character frequency: passed")
