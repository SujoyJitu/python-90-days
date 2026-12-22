"""Chunk list."""
def chunk(a,n): return [a[i:i+n] for i in range(0,len(a),n)]


if __name__ == "__main__":
    print(chunk([1,2,3,4,5],2))
