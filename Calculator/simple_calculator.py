opeartor = input("Enter the Opeartor (+ , - , * , / , //):")

num1 = float(input("Enter your 1st number: "))
num2 = float(input("Enter your 2nd number: "))

if opeartor == "+": 
 print(round(num1 + num2 , 3))
 
elif  opeartor == "-": 
 print(round(num1 - num2 , 3))
 

elif  opeartor == "*": 
 print(round(num1 * num2 , 3))


elif  opeartor == "/":
 print(round(num1 / num2 , 3)) 


elif  opeartor == "//": 
 print(round(num1 // num2 , 3))

else:
 print(f"{opeartor} is not valid, please typr another :)")
  