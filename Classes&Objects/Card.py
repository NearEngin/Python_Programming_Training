class VISA():
    def __init__(self,name,number):
        self.name=name
        self.number=number
    def disp(self):
        print(self.name)
        print(self.number)
    def compute(self, type, amnt):
        return amnt*0.01
class HPVISA(VISA):
    def compute(self, type, amnt):
        points=super().compute(type,amnt)
        if type=="Fuel":
            points+=10
        return points

# Input
card_type = input('CARD.')
holder_name = input('NAME.')
card_number = input('NUMBER.')
amount = float(input('AMOUNT.'))
purchase_type = input('TYPE.')

# Processing
if card_type == "VISA":
    card = VISA(holder_name, card_number)
    card.disp()
    print(f"{card.compute(purchase_type, amount):.2f}")

elif card_type == "HPVISA":
    card = HPVISA(holder_name, card_number)
    card.disp()
    print(f"{card.compute(purchase_type, amount):.2f}")

else:
    print("InvalidChoice")