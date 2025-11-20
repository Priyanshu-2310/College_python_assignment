n = int(input())

for _ in range(n):
    SH, SM, EH, EM = map(int, input().split())

    h = EH - SH
    m = EM - SM

    if m < 0:
        m += 60
        h -= 1

    print(h, m)
