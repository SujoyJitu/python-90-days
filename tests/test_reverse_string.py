import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from reverse_string import *

assert reverse("python") == 'nohtyp'
print("reverse string: passed")
