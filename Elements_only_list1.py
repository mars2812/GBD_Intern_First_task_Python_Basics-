def set_difference(list1, list2):
    return set(list1) - set(list2)

# User input
list1 = input("Enter first list of numbers (space-separated): ").split()
list1 = [int(x) for x in list1]

list2 = input("Enter second list of numbers (space-separated): ").split()
list2 = [int(x) for x in list2]

print("Elements only in list1 are :", set_difference(list1, list2))
