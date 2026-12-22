"""Accuracy score."""
def accuracy(true,pred): return sum(t==p for t,p in zip(true,pred))/len(true)


if __name__ == "__main__":
    print(accuracy([1,0,1,1],[1,0,0,1]))
