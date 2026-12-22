import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from anagram import *

assert is_anagram("listen","silent") == True
print("anagram: passed")
