a = int(input("Enter a number: "))
square = a ** 2
digits = len(str(a))
square_str = str(square)
right = square%(10**digits)
left = square//(10**digits)
if left + right == a:
    print("YES")
else:
    print("NO")