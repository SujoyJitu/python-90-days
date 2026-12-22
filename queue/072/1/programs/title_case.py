"""Title case."""
def title_case(s): return " ".join(w.capitalize() for w in s.split())


if __name__ == "__main__":
    print(title_case("hello from tianjin"))
