
import re
from collections import Counter
import matplotlib.pyplot as plt

print("================================")
print("      WORD FREQUENCY COUNTER")
print("================================")

text = input("\nEnter a paragraph:\n")

# Convert text into lowercase
text = text.lower()

# Remove punctuation and extract words
words = re.findall(r'\b[a-z]+\b', text)

# Count word frequencies
word_count = Counter(words)

# Display total words
print("\nTotal number of words:", len(words))

# Display unique words
print("Total unique words:", len(word_count))

# Display frequency of each word
print("\nWord Frequency:")
print("----------------------------")

for word, count in word_count.most_common():
    print(word, ":", count)

# Display most frequent word
if word_count:
    most_common = word_count.most_common(1)[0]
    print("\nMost frequent word:", most_common[0])
    print("Frequency:", most_common[1])

# Plot word frequency graph
if word_count:
    top_words = word_count.most_common(10)

    words_list = [item[0] for item in top_words]
    frequencies = [item[1] for item in top_words]

    plt.figure(figsize=(10, 5))
    plt.bar(words_list, frequencies)
    plt.xlabel("Words")
    plt.ylabel("Frequency")
    plt.title("Word Frequency Counter")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
else:
    print("No words found!")
