import sys

lines = sys.stdin.read().split()
t = int(lines[0])

for case in range(1, t + 1):
    n = int(lines[case])

    if n % 2 == 1:
        print(-1)
        continue

    # 尽量少船：多选 6 单元的 B
    b = n // 6
    while b >= 0:
        if (n - 6 * b) % 4 == 0:
            a = (n - 6 * b) // 4
            mn = a + b
            break
        b -= 1
    else:
        print(-1)
        continue

    # 尽量多船：多选 4 单元的 A
    a = n // 4
    while a >= 0:
        if (n - 4 * a) % 6 == 0:
            b = (n - 4 * a) // 6
            mx = a + b
            break
        a -= 1

    print(mn, mx)
