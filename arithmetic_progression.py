def arithmetic_progression(a, d, n):
    return [a + i * d for i in range(n)]

a = int(input("Enter the first term (a): "))
d = int(input("Enter the common difference (d): "))
n = int(input("Enter the number of terms (n): "))
print("The first", n, "terms of AP:", arithmetic_progression(a, d, n))
