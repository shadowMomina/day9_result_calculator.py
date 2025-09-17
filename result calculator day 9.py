# day9_result_calculator.py
# -------------------------
# Day 9 – Result Calculator
# This beginner-friendly script asks for marks of different subjects,
# calculates total marks, percentage and grade, and shows the result.
# It is written in simple Python with comments so new learners can follow easily.

# Step 1: Ask the user how many subjects they have
print("Welcome to the Result Calculator!\n")

num_subjects = int(input("Enter the number of subjects: "))

# Step 2: Create an empty list to store marks
marks = []

# Step 3: Ask marks for each subject and add them to the list
for i in range(num_subjects):
    # i starts from 0, so we use i+1 to show Subject 1, Subject 2, ...
    mark = float(input(f"Enter marks for subject {i+1} (out of 100): "))
    marks.append(mark)  # add the mark to the list

# Step 4: Calculate total marks
total_marks = sum(marks)  # sum() adds all numbers in the list

# Step 5: Calculate percentage
# (total marks / total possible marks) * 100
max_total = num_subjects * 100  # assuming each subject is out of 100
percentage = (total_marks / max_total) * 100

# Step 6: Decide grade based on percentage using if-elif-else
if percentage >= 80:
    grade = "A+"
elif percentage >= 70:
    grade = "A"
elif percentage >= 60:
    grade = "B"
elif percentage >= 50:
    grade = "C"
else:
    grade = "F"

# Step 7: Show the results to the user
print("\n--- Result ---")
print("Marks you entered:", marks)
print(f"Total Marks: {total_marks} out of {max_total}")
print(f"Percentage: {percentage:.2f}%")
print(f"Grade: {grade}")

# Step 8: Simple feedback message
if grade == "F":
    print("Don't worry — practice more and you'll improve!")
else:
    print("Great work! Keep it up.")
