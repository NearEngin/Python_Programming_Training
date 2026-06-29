n=5
temp=1
for i in range(n,0,-1):
    print(" "*i,end='')
    print("*"*temp, end='\n',sep='')
    temp+=1