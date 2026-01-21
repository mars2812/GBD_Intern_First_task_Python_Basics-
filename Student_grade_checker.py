def check_result(marks):
    if marks < 0 or marks > 100:
        return "Invalid Marks"
    elif marks >= 80:
        return "Students obtained Distinction"
    elif marks >= 40:
        return "Student is Passed"
    else:
        return "Student is Failed"

try:
    marks = float(input("Enter the student marks: "))
    print(check_result(marks))
except ValueError:
    print("Invalid input")
