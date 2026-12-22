"""Dice roller."""
import random
def roll(n=2): return [random.randint(1,6) for _ in range(n)]


if __name__ == "__main__":
    print(roll())
