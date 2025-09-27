num1= float(input('enter number: 1'))
num2= float(input('enter number: 2'))
choice = input('enter your choice = , - *')
if choice == '+':
    print(f"Addition{num1 + num2}")
elif choice == '-':
    print(f" Subtraction{num1 - num2}")
elif choice == '*':
    print(f"Multiplication{num1 * num2}")
else:
    print('invalid choice')
    