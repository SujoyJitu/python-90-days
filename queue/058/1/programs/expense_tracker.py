"""Expense tracker."""
def total(items):
    out={}
    for category,amount in items: out[category]=out.get(category,0)+amount
    return out


if __name__ == "__main__":
    print(total([("food",20),("bus",5),("food",15)]))
