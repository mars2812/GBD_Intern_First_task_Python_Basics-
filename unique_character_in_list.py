def unique_characters(strings):
    return set(''.join(strings))

# User input
strings = input("Enter strings separated by commas: ").split(',')
strings = [s.strip() for s in strings if s.strip()]

print("Unique characters in all strings:", unique_characters(strings))
