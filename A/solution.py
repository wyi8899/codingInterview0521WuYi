import sys

lines = sys.stdin.read().split()
t = int(lines[0])
i = 1
out = []

for _ in range(t):
    x = int(lines[i])
    n = int(lines[i + 1])
    i += 2
    # 奇数个波：x,-x,x... 最后剩一个 x；偶数个互相抵消为 0
    out.append(str(x if n % 2 else 0))

print('\n'.join(out))
