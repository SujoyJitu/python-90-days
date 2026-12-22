import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from title_case import *

assert title_case("hello from tianjin") == 'Hello From Tianjin'
print("title case: passed")
