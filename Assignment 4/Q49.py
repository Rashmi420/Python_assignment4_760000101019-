# Assignment 4 - Question 49
# Keep student_marks.py in this folder.
import student_marks
marks=[float(x) for x in input("Enter marks: ").split()]
print("Total:",student_marks.total_marks(marks))
print("Average:",student_marks.average_marks(marks))
print("Result:",student_marks.result(marks))
