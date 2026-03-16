# Group Name: DAN/EXT 35
# Group Members: 
#  1: Amrit Niure (s396426)
#  2: Dipesh Wagle (s394745)
#  3: Avash Aryal (s396741)
#  4: Prabesh Shrestha (s396742)

# Ask the user to enter a sentence
sentence = input("Enter a sentence: ")

# Split sentence into words
words = sentence.split()  # Split on spaces
total_words = len(words)  # Count total words

# Find the longest word
longest_word = words[0]  # Start with the first word
for word in words:
    if len(word) > len(longest_word):
        longest_word = word

# Display results
print("\nResults:")
print("Total words:", total_words)
print("Longest word:", longest_word, "({} letters)".format(len(longest_word)))

# Display sentence in different cases
print("Uppercase:", sentence.upper())
print("Lowercase:", sentence.lower())
print("Title case:", sentence.title())
print("Reversed:", sentence[::-1])  # Reverse string using slicing