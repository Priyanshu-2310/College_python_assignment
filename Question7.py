amt = int(input())
d = int(input())


if d == 100:
    print("100 rupees note:", amt // 100)
    amt = amt % 100

if d <= 50:
    print("50 rupees note:", amt // 50)
    amt = amt % 50

if d <= 20:
    print("20 rupees note:", amt // 20)
    amt = amt % 20

if d <= 10:
    print("10 rupees note:", amt // 10)
    amt = amt % 10

if d <= 5:
    print("5 rupees note:", amt // 5)
    amt = amt % 5

if d <= 2:
    print("2 rupees note:", amt // 2)
    amt = amt % 2

if d <= 1:
    print("1 rupees note:", amt // 1)
