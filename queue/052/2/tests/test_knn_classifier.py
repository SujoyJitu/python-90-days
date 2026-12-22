import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from knn_classifier import *

assert predict([(1,"small"),(2,"small"),(3,"small"),(9,"big"),(10,"big")],2.5) == 'small'
print("knn classifier: passed")
