ele = eval(input(":"))
new = []

for i in ele:
    if i not in new:
        new.append(i)

print(new)