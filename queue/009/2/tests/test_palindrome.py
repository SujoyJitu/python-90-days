import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from palindrome import *

assert is_palindrome("Never odd or even") == True
print("palindrome: passed")
