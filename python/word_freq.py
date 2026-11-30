from collections import Counter
with open("sample.txt") as f:
    text = f.read()

words = [w.strip(",.!?") for w in text.lower().split()]

count = Counter(words)
print(count.most_common(10))


