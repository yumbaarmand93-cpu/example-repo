#Part 1: Alternate Characters Upper/Lower
# Prompt the user for input
text = input("Enter a string: ")

# Create an empty string to store the result
result_chars = ""

# Loop through each character with its index
for i in range(len(text)):
    if i % 2 == 0:   # even index → uppercase
        result_chars += text[i].upper()
    else:            # odd index → lowercase
        result_chars += text[i].lower()

print("Alternate characters:", result_chars)

#Part 2: Alternate Words Lower/Upper
# Split the string into words
words = text.split()

# Create a new list to store transformed words
result_words = []

# Loop through each word with its index
for i in range(len(words)):
    if i % 2 == 0:   # even index word → lowercase
        result_words.append(words[i].lower())
    else:            # odd index word → uppercase
        result_words.append(words[i].upper())

# Join the words back into a string
final_result = " ".join(result_words)

print("Alternate words:", final_result)