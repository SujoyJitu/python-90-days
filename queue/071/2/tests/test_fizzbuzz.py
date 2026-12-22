import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "programs"))
from fizzbuzz import *

assert fizzbuzz(15) == [1, 2, 'Fizz', 4, 'Buzz', 'Fizz', 7, 8, 'Fizz', 'Buzz', 11, 'Fizz', 13, 14, 'FizzBuzz']
print("fizzbuzz: passed")
