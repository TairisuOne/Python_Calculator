# A simple python calculator that solves basic operations

import time

num1 = int(input("Enter a number: "))

choose_operation = input("Operation Type (+, -, /, *): ")

num2 = int(input("Enter a number: "))

print("Running Operation Calculator.....")
time.sleep(2) # delays the next set of code instructions by 2 sec.
print(f"Answer: {num1} {choose_operation} {num2}")