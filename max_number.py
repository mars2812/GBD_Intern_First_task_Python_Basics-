def find_maximum(numbers):
    if not numbers:
        return None
    maximum = numbers[0]
    for num in numbers[1:]:
        if num > maximum:
            maximum = num
    return maximum

try:
    numbers = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
    if numbers:
        print("Maximum number is: ", find_maximum(numbers))
    else:
        print("Please enter some numbers")
except ValueError:
    print("Invalid input")
