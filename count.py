filename = "solve.txt"
store = []
with open(filename, 'r', encoding = "utf-8") as file:
    for line in file:
        store.append(line)
print(len(store))