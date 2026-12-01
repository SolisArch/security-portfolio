ten = input("Enter file's name: ")
try:
    cnt = 0
    with open(ten) as f:
        for line in f:
            if cnt < 10:
                print(line.strip())
            cnt += 1
    print(cnt)
except FileNotFoundError:
    print("Cannot find file: ", ten)