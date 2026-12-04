# Student Marks Analysis System
# Codomax Digital Solutions Internship Project

# Function to get valid marks
def get_valid_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter marks in {subject} (0-100): "))

            if 0 <= marks <= 100:
                return marks
            else:
                print("Please enter marks between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter numbers only.")


# Function to calculate total marks
def calculate_total(marks):
    return sum(marks.values())


# Function to calculate average
def calculate_average(total, number_of_subjects):
    return total / number_of_subjects


# Function to calculate grade
def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


# Function to generate performance report
def generate_report(name, marks):
    total = calculate_total(marks)
    average = calculate_average(total, len(marks))
    grade = calculate_grade(average)

    # Check pass or fail in all subjects
    if all(mark >= 35 for mark in marks.values()):
        status = "PASS"
    else:
        status = "FAIL"

    print("\n===================================")
    print("       STUDENT PERFORMANCE REPORT")
    print("===================================")

    print("Student Name:", name)
    print("\nSubject-wise Marks:")

    for subject, mark in marks.items():
        print(f"{subject}: {mark:g}")

    print("-----------------------------------")
    print(f"Total Marks: {total:g}/500")
    print(f"Average Marks: {average:.2f}%")
    print("Grade:", grade)
    print("Result:", status)
    print("===================================")

    print("\nThank you for using the system!")


# Main program
print("===================================")
print("    STUDENT MARKS ANALYSIS SYSTEM")
print("===================================")

name = input("Enter student name: ").strip()

while not name:
    print("Name cannot be empty.")
    name = input("Enter student name: ").strip()

subjects = ["English", "Mathematics", "Science", "Computer", "Social Studies"]

marks = {}

for subject in subjects:
    marks[subject] = get_valid_marks(subject)

# Generate final report
generate_report(name, marks)