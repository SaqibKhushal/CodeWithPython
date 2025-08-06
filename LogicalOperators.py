# Student data
marks = 75
attendance = 85  # in percentage
project_submitted = True

# Passing criteria
passed_marks = marks >= 40
good_attendance = attendance >= 75
project_done = project_submitted == True

# Using logical operators
if passed_marks and good_attendance and project_done:
    print(" The student has passed successfully.")
elif passed_marks and (good_attendance or project_done):
    print("⚠ The student passed but needs to improve either attendance or submit project.")
elif not passed_marks:
    print(" The student failed due to low marks.")
else:
    print(" The student failed due to missing requirements.")
