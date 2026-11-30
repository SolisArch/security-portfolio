############## Function
def isEven(n):
    if n % 2 == 0:
        return True
    return false

def square(n):
    return n * n

print(isEven(2))
print(square(3))

################## List
age = [3, 6, 9, 2, 4, 10, 12, 8, 9, 18]
print(max(age))
print(min(age))
print(sum(age))

####################3 Dict
#diem = {"an": 3, "binh": 4}
tu = ['a', 'b', 'c', 'd', 'a', 'c', 'd']
dem = {}

for t in tu:
    if t in dem:
        dem[t] = dem[t] + 1
    else:
        dem[t] = 1
print(dem)

###################### String
cau = "  Hello, World"
print(cau.strip())
print(cau.lower())
print(cau.split())
print("Hello..".strip(".,?!")) 
ten = "Kevin Nguyen"
print(f"My name is: {ten}")


#########################  Counter
from collections import Counter
tu = ['a', 'b', 'c', 'd', 'a', 'c', 'd']
dem = Counter(tu)
print(dem)
print(dem.most_common(2)) ## most 2 common char


###########################
