import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from simple_interest import *

assert interest(1000,5,2) == 100.0
print("simple interest: passed")
