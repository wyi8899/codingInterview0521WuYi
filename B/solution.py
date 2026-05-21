import sys


def solve(n: int) -> str:
    # 4a + 6b = n  =>  2a + 3b = n/2, so n must be even.
    if n % 2 == 1:
        return "-1"

    # Minimum crafts: prefer Type B (6 units) as much as possible.
    b = n // 6
    while b >= 0:
        remainder = n - 6 * b
        if remainder % 4 == 0:
            a = remainder // 4
            min_crafts = a + b
            break
        b -= 1
    else:
        return "-1"

    # Maximum crafts: prefer Type A (4 units) as much as possible.
    a = n // 4
    while a >= 0:
        remainder = n - 4 * a
        if remainder % 6 == 0:
            b = remainder // 6
            max_crafts = a + b
            break
        a -= 1
    else:
        return "-1"

    return f"{min_crafts} {max_crafts}"


def main() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return

    t = int(data[0])
    results = [solve(int(data[i])) for i in range(1, t + 1)]
    sys.stdout.write("\n".join(results))


if __name__ == "__main__":
    main()
