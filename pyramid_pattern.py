def pyramid_pattern(n):
    for i in range(1, n+1):
        print(" " * (n-i) + "*" * (2*i-1))

num = int(input("Enter the number of rows for the pyramid: "))
pyramid_pattern(num)
