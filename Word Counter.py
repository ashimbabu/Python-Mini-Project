print("===== Word Counter Mini Project =====")

text = input("Enter a sentence or paragraph:\n")

# Count characters
total_characters = len(text)

# Count words
words = text.split()
total_words = len(words)

# Count spaces
total_spaces = text.count(" ")

print("\n===== Result =====")
print("Total Characters:", total_characters)
print("Total Words:", total_words)
print("Total Spaces:", total_spaces)
