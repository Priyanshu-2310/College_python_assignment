t = int(input())
for _ in range(t):
    a, b = map(int, input().split())
    

    x = a % 10

    if x == 0:
        print(0)
    elif x == 1:
        print(1)
    elif x == 5:
        print(5)
    elif x == 6:
        print(6)
    else:
       
        r = b % 4
        if r == 0:
            r = 4
        print(pow(x, r) % 10)
