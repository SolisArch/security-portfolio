with open("ten.txt") as f:
    content = f.read()
print(content)

with open("ten.txt") as f:
    for dong in f:
        print(dong.strip())