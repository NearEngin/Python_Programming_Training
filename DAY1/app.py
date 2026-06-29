amount=int(input("Enter the amount: "))
c100,c50,c20,c10,c5,c2,c1=0,0,0,0,0,0,0
if amount>=100:
    c100=amount//100
    amount%=100
if amount>=50:
    c50=amount//50
    amount%=50
if amount>=20:
    c20=amount//20
    amount%=20
if amount>=10:
    c10=amount//10
    amount%=10
if amount>=5:
    c5=amount//5
    amount%=5
    """_summary_
    """    """_summary_
    """if amount>=2:
    c2=amount//2
    amount%=2
if amount>=1:
    c1=amount//1
else:
    print("Invalid amount")
print("count of notes:", c100+c50+c20+c10+c5+c2+c1)
