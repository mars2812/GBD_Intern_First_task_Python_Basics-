def shift_string(s):
    """Shifts lowercase letters by +1, others stay same"""
    result = []
    for char in s:
        if 'a' <= char <= 'z':
            result.append(chr((ord(char) - 97 + 1) % 26 + 97))
        else:
            result.append(char)
    return ''.join(result)

text = input("Enter a string: ")
shifted = shift_string(text)
print("Shifted string is :", shifted)
