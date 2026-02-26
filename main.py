operator = input("Enter an operator(+ - * /): ")
num1 = float(input("Enter your first value: "))
num2 = float(input("Enter your second value: "))

if operator == "+":
    results = num1 + num2
    print(round(results, 2))

elif operator == "-":
    results = num1 - num2
    print(round(results, 2))

elif operator == "*":
    results = num1 * num2
    print(round(results, 2))

elif operator == "/":
    results = num1 / num2
    print(round(results, 2))

else:
    print(f"{operator} is an invalid operator")