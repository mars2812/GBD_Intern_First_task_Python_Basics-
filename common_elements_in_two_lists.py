# Get user input
list1 = [int(x) for x in input("Enter first list (space-separated): ").split()]
list2 = [int(x) for x in input("Enter second list (space-separated): ").split()]

common = []
temp_list2 = list2.copy()  

for item in list1:
    if item in temp_list2:
        common.append(item)
        temp_list2.remove(item)  
print(f"Common elements in both lists are : {common}")
