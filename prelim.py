# mikaela_mae_agban_prelim.py

# Input grades
attendance = float(input("Enter Attendance score: "))
assignment = float(input("Enter Assignment score: "))

quiz1 = float(input("Enter Quiz 1 score: "))
quiz2 = float(input("Enter Quiz 2 score: "))
quiz3 = float(input("Enter Quiz 3 score: "))

project = float(input("Enter Project score: "))
prelim_exam = float(input("Enter Prelim Exam score: "))

# Compute average quiz
average_quiz = (quiz1 + quiz2 + quiz3) / 3

# Class Standing components
attendance_grade = attendance * 0.10
assignment_grade = assignment * 0.10
quiz_grade = average_quiz * 0.50
project_grade = project * 0.30

# Class Standing Grade (70%)
class_standing = (attendance_grade + assignment_grade + quiz_grade + project_grade) * 0.70

# Major Exam (30%)
prelim_grade = prelim_exam * 0.30

# Final Grade
final_grade = class_standing + prelim_grade

# Display results
print("\n--- GRADE RESULTS ---")
print("Class Standing Grade:", round(class_standing, 2))
print("Prelim Grade:", round(prelim_grade, 2))
print("Final Grade:", round(final_grade, 2))
