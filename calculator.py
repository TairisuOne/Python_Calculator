# A simple python calculator that solves basic operations

import time

while True:
    # error handling 'try' and 'except' to check for correct value i.e Number
    try:
        num1 = int(input("Enter a number: "))
        num2 = int(input("Enter a number: "))
    except ValueError:

        print("Enter a valid number")
        continue # the program starts back to the start of the WHILE LOOP

    choose_operation = input("Operation Type (+, -, /, *): ")

    # conditional statements blocks to decide which operation runs
    # operations here...

    if choose_operation == "+":
        result = num1 + num2

    elif choose_operation == "-":
        result = num1 - num2

    elif choose_operation == "/":
        try:
            result = num1 / num2
        
        except ZeroDivisionError:
            result = "Error: Cannot divide by zero"

    elif choose_operation == "*":
        result = num1 * num2
    
    else:
        result = "Invalid Operation"

    print("Running Operation Calculator.....")
    time.sleep(2) # delays the next set of code instructions by 2 sec.
    print(f"Answer: {num1} {choose_operation} {num2} = {result}")

    # used to exit the loop if the user types quit with case-insensitive prompt
    exit_loop = input("Type 'quit' if you want to exit, anything else to continue: ").lower()

    if exit_loop == "quit":
        break
   