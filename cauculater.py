n1 = float(input("first number: "))
op = input(": ")
n2 = float(input("second number: "))
if op == "+":
    print(n1 + n2)
elif op == "-":
    print(n1 - n2)
elif op == "*":
    print(n1 * n2)
elif op == "/":
    print(n1 / n2)
elif op == "%":
    print(n1 % n2)
else:
    print("ERROR:unknown operator")