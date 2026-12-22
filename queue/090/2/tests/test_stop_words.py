import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from stop_words import *

assert clean("The future of AI is bright") == ['future', 'ai', 'bright']
print("stop words: passed")
