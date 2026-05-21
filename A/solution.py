import sys


def total_energy(x: int, n: int) -> int:
    """Alternating sequence x, -x, x, -x, ... starting with x."""
    return x if n % 2 == 1 else 0


def main() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return

    t = int(data[0])
    idx = 1
    results = []

    for _ in range(t):
        x = int(data[idx])
        n = int(data[idx + 1])
        idx += 2
        results.append(str(total_energy(x, n)))

    sys.stdout.write("\n".join(results))


if __name__ == "__main__":
    main()
