a = int(input("Enter 1st num: "))
b = int(input("Enter 2nd num: "))
oprator = input("(+ - * / //) : ")

if oprator == "+":
    print(a + b)

elif oprator == "-":
    print(a - b)
    
elif oprator == "*":
    print(a * b)

elif oprator == "/":
    print(a / b)

elif oprator == "//":
    print(a // b)
else:
    print("Invalid input: check your input") 