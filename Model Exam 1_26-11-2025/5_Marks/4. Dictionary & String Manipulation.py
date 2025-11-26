sentence = input("Enter a sentence: ")
sentence = sentence.lower()
print("The Sentense Are Lower:",sentence.lower())
words = sentence.split()
print("Split the Sentence",sentence.split())
frequency = {}
for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1
print(frequency)
