with open("sample.txt") as f:
    text = f.read()

words = [w.strip(",.!?") for w in text.lower().split()]

count = {}
for tu in words:
    if tu in count:
        count[tu] += 1
    else:
        count[tu] = 1


print(sorted(count.items(), key=lambda x: x[1], reverse=True)[:10])



