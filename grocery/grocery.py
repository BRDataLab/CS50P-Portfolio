count = {}
grocery_list = []
try:
    while True:
        item = input("").lower().strip()
        grocery_list.append(item)
        continue
except EOFError:
    for i in grocery_list:
        if i in count:
            count[i] += 1
        else:
            count[i] = 1

for i in sorted(count):
    print(f"{count[i]} {i.upper()}")
