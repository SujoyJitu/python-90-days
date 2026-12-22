"""Min max scaling."""
def scale(a):
    lo,hi=min(a),max(a)
    return [(x-lo)/(hi-lo) if hi>lo else 0 for x in a]


if __name__ == "__main__":
    print(scale([10,20,30]))
