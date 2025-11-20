# Given three numbers find the maximum of three numbers using the ternary operator.


a = int(input("Enter your number = "))
b = int(input("Enter your number = "))
c = int(input("Enter your number = "))


max_value = a if (a > b and a > c) else (b if b > c else c)

print(max_value)
