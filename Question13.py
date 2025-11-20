n = int(input())
i = 1

while n > 0:
    
    if n - i <= 0:
        print("Ramesh")
        break
    n = n - i

    
    if n - (2*i) <= 0:
        print("Suresh")
        break
    n = n - (2*i)

    i += 1
