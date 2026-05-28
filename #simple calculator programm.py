#simple calculator programm
num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))
operator = (input("Enter operator: "))
if operator == "+":
    print(f"Addition of 2numbers is {num1 + num2}")
elif operator == "-":
    print(f"Subtraction of 2numbers is {num1 - num2}")
elif (operator == "*"):
    print(f"Multiplication of 2numbers is {num1 * num2}")
elif (operator == "/"):
     print(f"Division of 2numbers is {num1 / num2}")  
else:
    print("Invalid operator")  