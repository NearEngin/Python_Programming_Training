a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
c=int(input("Enter third number:"))
d=int(input("Enter fourth number:"))
flag=0
if a>=b:
    if a>=c:
        if a>=d:
            flag=a
elif b>=c:
    if b>=d:
        flag=b
elif c>=d:
    flag=c
else:
    flag=d
print(flag, "is the largest")
