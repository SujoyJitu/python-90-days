import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from cosine_similarity import *

assert cosine([1,2,3],[2,4,6]) == 1.0
print("cosine similarity: passed")
