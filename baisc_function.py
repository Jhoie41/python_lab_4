#Define a function greet_user() that takes a name (string) as a parameter 
def greet_user(name=""):
#prints a greeting, e.g., "Hello, <name>! Welcome!". 
    if name:
        print(f"Hello, {name}! Welcome!")
    else:
# If no name is provided (you can simulate this by calling greet_user() with an empty string 
# or by using a default parameter value), it should print "Hello! Welcome!".
        print("Hello, Welcome!")
name=str(input("Enter your name: "))
greet_user(name)

print("\n-----Add number-----")

#Define a function add_two_numbers(a, b) that returns the sum of two numbers a and b.
def add_two_numbers(a,b):
    result=a+b
    print(f"The sum of {a} and {b} is {result}")
    
add_two_numbers(5,6)

print("\n------even number----")
#Define a function is_even(num) that returns True if num is even or False otherwise.
def is_even(num):
    if num%2==0:
        print(f"{num} is even: True")
    else:
        print(f"{num} is odd: False")

is_even(5)
is_even(6)

