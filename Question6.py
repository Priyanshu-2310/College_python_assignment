num1 = input("Enter first number = ")
num2 = input("Enter second number = ")

reversenum1 = num1[::-1]
reversenum2 = num2[::-1]

sum = int(reversenum1) + int(reversenum2)

print(int(str(sum)[::-1]))




