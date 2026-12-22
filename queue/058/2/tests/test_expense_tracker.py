import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from expense_tracker import *

assert total([("food",20),("bus",5),("food",15)]) == {'food': 35, 'bus': 5}
print("expense tracker: passed")
