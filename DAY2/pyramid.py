n=5
temp=n-1
for i in range(1,n+1,2):
    print(" "*temp,"*"*i," "*temp,sep=" ")
    temp-=1