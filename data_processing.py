#Define a function get_average_grade(grades_tuple), that takes a tuple of numeric grades and returns the average
#Include a try/except to handle the case if the tuple is empty (to avoid division by zero), returning None or printing a warning in that case.
def get_average_grade(grade_tuple):
    try:
        Average= sum(grade_tuple) / len(grade_tuple)
        return Average
    except ZeroDivisionError:
        print("Error: Grade tuple is empty")
        return None

grade= (90,89,77,66)
result = get_average_grade(grade)
print("The average of", grade, "is", result)

#Dictionary containing course n ame and tuples of grades
course_grade={
    "Maths": (60,77,80,50),
    "Science": (45,65,89,77,6),
    "History": (55,90,98,77),
    "English": ()
}
for course, grade_tuple in course_grade.items():
    average=get_average_grade(grade_tuple)
    if average is not None:
        print(f"The average grade for {course} is {average}")
    else:
        print(f"The average grade for {course} could not be calculated.")
