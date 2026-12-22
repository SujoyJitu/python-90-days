import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from train_test_split import *

assert split(list(range(10))) == ([0, 1, 2, 3, 4, 5, 6, 7], [8, 9])
print("train test split: passed")
