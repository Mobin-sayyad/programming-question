# calculator.py - A simple calculator demonstrating Python basics
import math
import sys

class Calculator:
    """A simple calculator class to demonstrate Python OOP"""
    
    def __init__(self):
        self.history = []
    
    def add(self, a, b):
        """Add two numbers"""
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a, b):
        """Subtract b from a"""
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result
    
    def multiply(self, a, b):
        """Multiply two numbers"""
        result = a * b
        self.history.append(f"{a} × {b} = {result}")
        return result
    
    def divide(self, a, b):
        """Divide a by b"""
        try:
            result = a / b
            self.history.append(f"{a} ÷ {b} = {result}")
            return result
        except ZeroDivisionError:
            return "Error: Division by zero!"
    
    def power(self, a, b):
        """Raise a to the power of b"""
        result = math.pow(a, b)
        self.history.append(f"{a} ^ {b} = {result}")
        return result
    
    def show_history(self):
        """Show calculation history"""
        print("\nCalculation History:")
        for i, calculation in enumerate(self.history, 1):
            print(f"{i}. {calculation}")

def demonstrate_python_basics():
    """Function to demonstrate various Python concepts"""
    
    # 1. Variables and data types
    print("=== PYTHON DATA TYPES ===")
    name = "Python Learner"  # String
    age = 25                 # Integer
    height = 5.9             # Float
    is_beginner = True       # Boolean
    languages = ["Python", "JavaScript", "Java"]  # List
    person = {"name": "Alice", "age": 30}         # Dictionary
    
    print(f"Name: {name}, Type: {type(name)}")
    print(f"Age: {age}, Type: {type(age)}")
    print(f"Height: {height}, Type: {type(height)}")
    print(f"Is Beginner: {is_beginner}, Type: {type(is_beginner)}")
    print(f"Languages: {languages}, Type: {type(languages)}")
    print(f"Person: {person}, Type: {type(person)}")
    
    # 2. Control flow
    print("\n=== CONTROL FLOW ===")
    print("Conditional statements:")
    if age < 18:
        print("You're a minor")
    elif 18 <= age < 65:
        print("You're an adult")
    else:
        print("You're a senior")
    
    print("\nLoops:")
    print("For loop through list:")
    for language in languages:
        print(f"- {language}")
    
    print("\nWhile loop:")
    count = 3
    while count > 0:
        print(f"Countdown: {count}")
        count -= 1
    
    # 3. List comprehensions
    print("\n=== LIST COMPREHENSIONS ===")
    squares = [x**2 for x in range(1, 6)]
    print(f"Squares of numbers 1-5: {squares}")
    
    # 4. Functions
    print("\n=== FUNCTIONS ===")
    def greet(name, greeting="Hello"):
        return f"{greeting}, {name}!"
    
    message = greet("Python Learner")
    print(message)
    
    # 5. File I/O
    print("\n=== FILE I/O ===")
    try:
        with open("sample.txt", "w") as file:
            file.write("Hello, Python World!\nThis is a sample file.")
        print("Created sample.txt file")
        
        with open("sample.txt", "r") as file:
            content = file.read()
        print("File content:", content)
    except IOError as e:
        print(f"File error: {e}")

def main():
    """Main function to run the calculator"""
    print("Welcome to Python Calculator!")
    print("This program demonstrates Python programming concepts")
    
    # Demonstrate Python basics
    demonstrate_python_basics()
    
    # Calculator operations
    calc = Calculator()
    
    while True:
        print("\n=== CALCULATOR MENU ===")
        print("1. Add two numbers")
        print("2. Subtract two numbers")
        print("3. Multiply two numbers")
        print("4. Divide two numbers")
        print("5. Power (a^b)")
        print("6. Show history")
        print("7. Exit")
        
        choice = input("Enter your choice (1-7): ")
        
        if choice == '7':
            print("Thank you for using Python Calculator!")
            sys.exit()
        
        if choice in ['1', '2', '3', '4', '5']:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input! Please enter numbers.")
                continue
            
            if choice == '1':
                result = calc.add(num1, num2)
                print(f"Result: {result}")
            elif choice == '2':
                result = calc.subtract(num1, num2)
                print(f"Result: {result}")
            elif choice == '3':
                result = calc.multiply(num1, num2)
                print(f"Result: {result}")
            elif choice == '4':
                result = calc.divide(num1, num2)
                print(f"Result: {result}")
            elif choice == '5':
                result = calc.power(num1, num2)
                print(f"Result: {result}")
        
        elif choice == '6':
            calc.show_history()
        
        else:
            print("Invalid choice! Please try again.")

# Run the program if this file is executed directly
if __name__ == "__main__":
    main()