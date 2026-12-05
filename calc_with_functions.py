# Write separate functions for each operation: add(a,b), subtract(a,b), multiply(a,b), divide(a,b) each returning the result.

# function to add a and b
def add(a,b):
    return a+b

#function to subtract a,b
def subtract(a,b):
    return a-b

#function to multiply a,b
def multiply(a,b):
    return a*b

#function to divide a,b
def divide(a,b):
    try:
        return a/b
    except ZeroDivisionError:
        return "Error: cannot divide by zero"

# Write a calculate(a, b, op) function that takes two numbers and a symbol for operation, 
def calculate(a,b,op):
# and uses if/elif to call the correct operation function.
    if op== "+":
        return add(a,b)
    elif op =="-":
        return subtract(a,b)
    elif op =="*":
        return multiply(a,b)
    elif op =="/":
        return divide(a,b)
    else:
        return "Error: invalid operation"
#  It should handle an invalid operation by returning or printing an error message.
# In the main program, ask the user for two numbers and an operation (ore), but now use the calculate function to get the result and print it.
try: 
    num1 =float(input("Enter the first number: "))
    num2 =float(input("Enter the second number: "))
    operator= input("Enter an operator(+,-,* or /): ")
    result= calculate(num1,num2,operator)
    print("The result is:", result)
#Add exception handling to gracefully handle errors such as division by zero or invalid numeric input. 
# Use try/except around the input conversion and the division operation at minimum.
except ValueError:
    print("Error: please enter a valid number.")
