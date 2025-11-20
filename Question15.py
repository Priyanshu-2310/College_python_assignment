n = int(input())

row = [1]

for i in range(n):
    
    for x in row:
        print(x, end=" ")
    print()

    
    new = [1]
    for j in range(len(row) - 1):
        new.append(row[j] + row[j+1])
    new.append(1)

    row = new
