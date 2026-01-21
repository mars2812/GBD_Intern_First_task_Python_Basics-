def style_long_words(text):
    words = text.split()
    styled = []
    for word in words:
        if len(word) > 5:
            new_word = ''.join(char.upper() if i % 2 == 0 else char.lower() 
                               for i, char in enumerate(word))
            styled.append(new_word)
    return styled
user_text = input("Enter a sentence: ").strip()
if not user_text:
    user_text = "The quick brown fox jumps over the lazy dog"

result = style_long_words(user_text)
print("Styled words:", result)
