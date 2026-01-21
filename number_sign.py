def check_number(num):
    if num > 0:
        return "This is positive number "
    elif num < 0:
        return "This is negative number "
    else:
        return "Zero"

try:
    num = float(input("Enter a number: "))
    print(check_number(num))
except ValueError:
    print("Invalid number")
