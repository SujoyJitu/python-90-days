"""Todo list."""
def add(todos,task): return todos+[{"task":task,"done":False}]
def finish(todos,i): return [{**t,"done":True} if j==i else t for j,t in enumerate(todos)]


if __name__ == "__main__":
    print(finish(add([],"study Chinese"),0))
