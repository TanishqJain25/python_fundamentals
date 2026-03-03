weight = float(input("Enter your weight :"))
unit = input("Enter unit in  Kilograms or Pounds? (K or L):  ")

if unit == "K":
    weight *= 2.205
    unit = "Lbs."
    print(f"{weight} is: {round(weight , 2)} {unit}")

elif unit == "L":
    weight /= 2.205
    unit = "Kg."
    print(f"{weight} is: {round(weight , 2)} {unit}")

else:
    print(f"{unit} isn't valid")
    