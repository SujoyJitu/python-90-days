"""Queue ds."""
from collections import deque
def serve(names):
    q=deque(names)
    return [q.popleft() for _ in range(len(q))]


if __name__ == "__main__":
    print(serve(["A","B","C"]))
