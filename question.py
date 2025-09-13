# Hello and greeting

# Sum of two integers

# Factorial

# Reverse string

# Palindrome check

# Count vowels

# Fibonacci sequence

# Max in list

# Frequency counter

# Count lines in a file

#hello and greeting 

# name = input("Enter your name :")
# age = int(input("Enter your age : "))
# college = input("what's you're college name: ")

# print(f"---------intro----------")
# print(f"Name :         -- {name}")
# print(f"Your Age is:   -- {age}")
# # print(f"college name:  -- {college}")

# num1 = int(input("Enter your 1st num: "))
# num2 = int(input("Enter your 2nd num: "))

# sum = num1 + num2

# print(f"Your num1:{num1} + num2:{num2} = {sum}")


# #factorial 

def factorial(m):
    if m == 0 or m == 1:    # Use "or" here
        return 1
    else:
        return m * factorial(m - 1)

print(factorial(6))        # Output will be 720
