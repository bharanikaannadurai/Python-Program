def lcm(a, b):
    return abs(a * b) // math.gcd(a, b)

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
print("LCM of", x, "and", y, "is:", lcm(x, y))
