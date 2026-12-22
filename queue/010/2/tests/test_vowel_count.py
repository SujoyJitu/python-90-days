import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from vowel_count import *

assert vowels("Artificial Intelligence") == 10
print("vowel count: passed")
