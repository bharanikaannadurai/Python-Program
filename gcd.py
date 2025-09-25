import math

def gcd(a, b):
    return math.gcd(a, b)

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
print("GCD of", x, "and", y, "is:", gcd(x, y))
