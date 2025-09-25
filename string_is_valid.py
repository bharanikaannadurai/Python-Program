def is_number(s):
    try:
        float(s)
        return True
    except ValueError:
        return False

string = input("Enter a string: ")
if is_number(string):
    print(string, "is a valid number.")
else:
    print(string, "is not a valid number.")
