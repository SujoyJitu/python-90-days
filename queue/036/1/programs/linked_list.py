"""Linked list."""
class Node:
    def __init__(self,v,nxt=None): self.v,self.nxt=v,nxt
def build(a):
    head=None
    for v in reversed(a): head=Node(v,head)
    return head
def walk(n):
    while n:
        yield n.v; n=n.nxt


if __name__ == "__main__":
    print(list(walk(build([1,2,3]))))
