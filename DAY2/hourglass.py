n=7
print("*"*n)
temp=1
for i in range(n-2,0,-2):
    print(" "*temp,"*"*i," "*temp,sep="")
    temp+=1
temp=2
for i in range(3,n+1,+2):
    print(" "*temp,"*"*i," "*temp,sep="")
    temp-=1
    