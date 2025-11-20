# John is trying to solve the arithmetic series(AP). He wants to find two things in the series
# 1. He wants to find nth terms in the series
# 2. He wants to find the sum up to the nth term.


first_term = int(input("Enter first digit of series = "))
diff = int(input("Enter difference in the series = "))

n = int(input("Which term you want = "))

nthterm = first_term + (n - 1) * diff

sumation = n/2*(2*first_term + (n - 1)*diff )

print(nthterm)
print(sumation)


