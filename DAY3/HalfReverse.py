name=input("Enter String:")
length=len(name)
half=length//2
new1=name[half::-1]
new2=name[half+1::1]
print(new1+new2)