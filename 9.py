text = ''
word = input()

while word != '':
    text += word + ' '
    word = input()

cleared_text = ''

for char in text:
    cleared_text += ' ' if char in '.,!—?«»;:-/()"\'' else char

words = cleared_text.split()
words_lower = []

for word in words:
    words_lower.append(word.lower())

unique_words = []
frequency = []

for word in words_lower:
    found = False
    for i in range(len(unique_words)):
        if unique_words[i] == word:
            frequency[i] += 1
            found = True
            break
    if not found:
        unique_words.append(word)
        frequency.append(1)

for i in range(len(frequency)):
    for j in range(len(frequency) - 1):
        if frequency[j] < frequency[j + 1]:
            frequency[j], frequency[j + 1] = frequency[j + 1], frequency[j]
            unique_words[j], unique_words[j + 1] = unique_words[j + 1], unique_words[j]

for word in unique_words:
    print(word)
