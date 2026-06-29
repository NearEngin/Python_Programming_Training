NoOfTicket=int(input("Enter no of tickets:"))
price=float(input("Enter Price:"))
category=int(input("Enter Cat(1 for student):"))
amount=price*NoOfTicket
discount=0
#EDGE Cases
if NoOfTicket>15:
    discount+=20
if category==1:
    discount+=5
if discount>0:
    amount-=(amount*discount/100)
    if NoOfTicket>15 and category==1:
        print("2 Discount")
    elif NoOfTicket>15:
        print("1 Discount")
    else:
        print("Student Discount")
else:
    print("No Discount")
print("Total Amount", amount)
