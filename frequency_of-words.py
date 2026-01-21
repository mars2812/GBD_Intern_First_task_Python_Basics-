def word_frequency(text):
    result = {}
    words = text.split()
    for word in words:
        result[word] = result.get(word, 0) + 1
    return result

# Get user input
text = input("Enter a sentence: ")
print("\nWord frequencies:")
print(word_frequency(text))
