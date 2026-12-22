"""Knn classifier."""
from collections import Counter
def predict(data,point,k=3):
    near=sorted(data,key=lambda d:abs(d[0]-point))[:k]
    return Counter(label for _,label in near).most_common(1)[0][0]


if __name__ == "__main__":
    print(predict([(1,"small"),(2,"small"),(3,"small"),(9,"big"),(10,"big")],2.5))
