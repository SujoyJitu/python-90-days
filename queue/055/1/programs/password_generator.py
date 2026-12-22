"""Password generator."""
import secrets,string
def generate(n=12): return "".join(secrets.choice(string.ascii_letters+string.digits) for _ in range(n))


if __name__ == "__main__":
    print(generate())
