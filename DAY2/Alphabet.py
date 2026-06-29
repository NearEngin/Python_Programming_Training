lst="ABCDE"
for i in range(len(lst)+1):
    for j in range(i):
        print(lst[j], end="")
    print()
