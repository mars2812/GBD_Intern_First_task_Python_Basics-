def group_by_age(people):
    result = {}
    for person in people:
        age = person['age']
        name = person['name']
        if age not in result:
            result[age] = []
        result[age].append(name)
    return result

# Get user input
people = []
n = int(input("How many people? "))
for i in range(n):
    name = input(f"Enter name of person {i+1}: ")
    age = int(input(f"Enter age of {name}: "))
    people.append({'name': name, 'age': age})

# Show result
print("\nGrouped by age:")
print(group_by_age(people))
