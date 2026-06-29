RainSize=int(input("Enter rain in mm:"))
if RainSize>=0 and RainSize<=1:
    print("No Rain")
elif RainSize>1 and RainSize<=5:
    print("Light Rain")
elif RainSize>5 and RainSize<=10:
    print("Medium rain")
elif RainSize>10:
    print("Heavy rain")
else:
    print("Invalid")