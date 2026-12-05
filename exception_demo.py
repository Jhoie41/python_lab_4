#Define a function safe_divide(a, b)
def safe_divide(a,b):
#that returns the result of a / b if b is not zero
    if b==0:
        raise ValueError("Cannot divide by zero")
    else:
        print("The result is ", a/b)
safe_divide(9,3)
#Use a try/except structure to call safe_divide with some test values that include a zero divisor
try:
     num1=7
     num2=0
     result=safe_divide(num1,num2)
     print("The result is:", result)
except ValueError as error:
     print("Error:", error)
#Include a finally clause in the try/except that prints a message like 
# “Division operation completed” whether or not an error occurred.
finally:
     print("Division operation completed")


#  #Also demonstrate catching a generic exception by performing an unsafe operation 
#  # (for example, converting an invalid string to int in a try block) 
try:
     num = int("hello")
     print("number:", num)
   # and catching the generic Exception to print a message.   
except Exception as error:
     print("An unexpected error occured:", error)
