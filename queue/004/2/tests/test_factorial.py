import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from factorial import *

assert factorial(5) == 120
print("factorial: passed")
