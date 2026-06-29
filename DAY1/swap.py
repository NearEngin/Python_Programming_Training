a=1
b=2
print("Before swap: a =", a, "b =", b)
a,b=b,a
print("After swap: a =", a, "b =", b)

# Using Bitwise
a=1
b=2
print("Before swap: a =", a, "b =", b)
a=a^b
b=a^b
a=a^b
print("After swap: a =", a, "b =", b)   

# Using Arithmetic
a=1
b=2
print("Before swap: a =", a, "b =", b)
a=a+b
b=a-b
a=a-b
print("After swap: a =", a, "b =", b)