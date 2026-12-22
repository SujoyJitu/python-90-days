"""Stack."""
class Stack:
    def __init__(self): self.items=[]
    def push(self,x): self.items.append(x)
    def pop(self): return self.items.pop() if self.items else None
def demo():
    s=Stack(); s.push(1); s.push(2); return s.pop()


if __name__ == "__main__":
    print(demo())
