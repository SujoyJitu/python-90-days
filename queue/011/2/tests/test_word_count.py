import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from word_count import *

assert count_words("to be or not to be") == {'to': 2, 'be': 2, 'or': 1, 'not': 1}
print("word count: passed")
