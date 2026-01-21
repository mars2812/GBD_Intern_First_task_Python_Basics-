# using function and loops 
def product_of_others(numbers):
    result = []
    for i in range(len(numbers)):
        prod = 1
        for j in range(len(numbers)):
            if i != j:
                prod *= numbers[j]
        result.append(prod)
    return result

user_input = input("Enter numbers separated by spaces: ")
numbers = [int(x) for x in user_input.split()]
result = product_of_others(numbers)
print(f"Output: {result}")

# using list comprehension with user input:
numbers = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
result = [eval('*'.join(str(numbers[j]) for j in range(len(numbers)) if j != i)) for i in range(len(numbers))]

print(f"Output: {result}")