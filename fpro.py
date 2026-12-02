print("pythone code is running")
print("this program is make by vednga")
n = input("enter name: ")
print(f"so {n} ji please chose an option")

op = input("Enter operator that you want to do (+, -, *, /): ")
a = float(input("enter number a: "))
b = float(input("enter number b: "))

if op == "+":
    print("Result:", a + b)
elif op == "-":
    print("Result:", a - b)
elif op == "*":
    print("Result:", a * b)
elif op == "/":
    if num2 != 0:
        print("Result:", a / b)
    else:
        print("Error: Cannot divide by zero.")
else:
    print("Invalid operator.")

c = input("hit enter to quit")
