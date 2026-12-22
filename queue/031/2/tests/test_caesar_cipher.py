import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from caesar_cipher import *

assert encrypt("Hello",3) == 'Khoor'
print("caesar cipher: passed")
