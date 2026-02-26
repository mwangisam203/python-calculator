
num1 = float(input("Enter your first value: "))

operator = input("Enter operator(+ - * /): ")

num2 = float(input("Enter your second value: "))

if operator == "+":
    results = num1 + num2
    
elif operator == "-":
    results = num1 - num2

elif operator == "*":
    results = num1 * num2
    
elif operator == "/":
    if num2 != 0:
        results = num1 / num2
    else:
        print("ZeroDivision error")
        results = None

else:
    print(f"{operator} is an invalid operator")
    results = None


# Print result only if calculation worked
if results is not None:
    print(round(results, 2))