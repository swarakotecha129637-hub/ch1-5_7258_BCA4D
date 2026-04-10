# Input sentence
text = input("Enter text: ")

# Remove punctuation and split
text = text.replace(".", "")
words = text.split()

# Dictionary for frequency
freq = {}

for word in words:
    word = word.capitalize()
    freq[word] = freq.get(word, 0) + 1

# Sort and display
for key in sorted(freq):
    print(key, ":", freq[key])
