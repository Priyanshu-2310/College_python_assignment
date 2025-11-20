def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

t = int(input())
for _ in range(t):
    x, y = map(int, input().split())
    g = gcd(x, y)
    l = (x * y) // g
    print(g, l)
