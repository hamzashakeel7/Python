
num1 = int(input("Enter number 1: "))
num2 = int(input("Enter number 2: "))
choice = input("What do you want (+, -, *, /): ")

if choice == "+":
    sum = num1 + num2
    print(f"Your sum is {sum}")
elif choice == "-":
    sum = num1 - num2
    print(f"Your sum is {sum}")
elif choice == "*":
    sum = num1 * num2
    print(f"Your sum is {sum}")
elif choice == "/":
    sum = num1 / num2
    print(f"Your sum is {sum}")
else:
    print("Enter proper number and operator")