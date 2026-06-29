character="l@o1234"
flag1,flag2,flag3,flag4=0,0,0,0
if len(character)>=8:
    for letter in character:
        if letter in 'QWERTYUIOPASDFGHJKLZXCZVBNM':
            flag1=1
        if letter in 'qwertyuiopasdfghjklzxcvbnm':
            flag2=1
        if letter in '1234567890':
            flag3=1
        if letter in '!@#$%^&*()!_+-=-+*/':
            flag4=1
else:
    print("More than 8 character req")
if flag1==1 and flag2==1 and flag3==1 and flag4==1:
    print("Strong")
else:
    print("weak")