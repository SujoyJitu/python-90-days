import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from dice_roller import *

assert all(1 <= x <= 6 for x in roll())
print("dice roller: passed")
