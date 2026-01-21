def calculate_sum(numbers):
    total = 0
    step = 1
    for number in numbers:
        print(f"Step {step}: {total} + {number} = {total + number}")
        total += number
        step += 1
    return total

try:
    numbers = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
    if numbers:
        total = calculate_sum(numbers)
        print("Total sum:", total)
    else:
        print("Please enter at least one number")
except ValueError:
    print("Invalid input")



# this can be done by using sum(numbers) with list comprehension 
# List comprehension iterates once to convert strings to floats: [float(x) for x in input().split()]
#sum(numbers) internally iterates again to add all numbers
try:
    numbers = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
    print("Sum:", sum(numbers))
except ValueError:
    print("Invalid input")
