import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from temperature import *

assert c_to_f(25) == 77.0
print("temperature: passed")
