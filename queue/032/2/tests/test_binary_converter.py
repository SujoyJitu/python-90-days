import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from binary_converter import *

assert to_binary(42) == '101010'
print("binary converter: passed")
