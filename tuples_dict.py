#Creates a tuple months containing the names of the twelve months
months=("January", "Febuary", "March", "April", "May", "June", "July",
         "August", "September", "October", "November", "December")

#Prints the first and last month from the tuple (index 0 and index -1)
print("The first month is",months[0])
print("The last month is",months[-1])  

#Attempts to modify the tuple (e.g., months[0] = "NewMonth") 
#inside a try/except block to demonstrate that tuples are immutable.
try:
    months[0]="NewMonth"
#Catch the exception and print a message like: "Tuples are immutable, error: <error_message>".
except TypeError:
    print("Tuples are immutable, Error: Tuple object does not support item assignment")


    print("\n ----- Student Record -----")

#Creates a dictionary students where keys are student names and values are their grades
students= {"Adam": "75", "Beauty": "50", "Clara": "66", "Damon": "33", "Evan": "90"}

#Adds a new student and grade to the dictionary, then prints all student names and grades.
students["Dali"]= "88"
print("The new student dictionary is:",students)

#Updates one of the existing student’s grades, then prints the updated entry.
students["Beauty"]= "80"
print("The updated student dictionary is:", students)

#Uses a loop to print out each student’s name and grade in a formatted way, e.g., "Alice: 90"
for name, grade in students.items():
    print(f"{name}: {grade}")