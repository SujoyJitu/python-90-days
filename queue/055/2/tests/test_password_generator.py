import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from password_generator import *

assert len(generate()) == 12
print("password generator: passed")
