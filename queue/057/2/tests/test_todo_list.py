import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from todo_list import *

assert finish(add([],"study Chinese"),0) == [{'task': 'study Chinese', 'done': True}]
print("todo list: passed")
