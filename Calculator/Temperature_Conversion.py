unit = input("Enter Temperature in Celcius or Fahrenheit (C/F): ")
temp = float(input("Enter the temperture: "))

if unit == "C":
     temp = round((9 * temp) / 5 + 32 , 2)
     print(f"The temperature in Fahrenheit is {temp}'F")

elif unit == "F":
    temp = round((temp - 32) * 5 / 9 , 2)
    print(f"The temperature in Celcius is {temp}'C")

else:
    print(f"{unit} isn't valid unit of measurement.")