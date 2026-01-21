def find_gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    if num1 > 0 and num2 > 0:
        print("GCD:", find_gcd(num1, num2))
    else:
        print("Please enter positive integers")
except ValueError:
    print("Invalid input")
