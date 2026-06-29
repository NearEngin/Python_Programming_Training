a = 1345

temp = a
string = str(a)

odiff = None
flag = True

for i in range(len(string)-1):

    val = temp % 10
    temp = temp // 10

    nval = temp % 10

    ndiff = val - nval

    if odiff is None:
        odiff = ndiff
    elif odiff != ndiff:
        flag = False
        break

if flag:
    print("Fancy")
else:
    print("Not Fancy")