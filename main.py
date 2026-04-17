# ================================
# Student Grade Calculator
# Author: Your Name
# Description: A simple CLI app to
#   manage and calculate student grades
# ================================

students = {}

def add_student(name):
    """Add a new student."""
    if name not in students:
        students[name] = []
        print(f"Student '{name}' added.")
    else:
        print(f"Student '{name}' already exists.")

def add_grade(name, grade):
    """Add a grade for a student."""
    if name in students:
        if 0 <= grade <= 100:
            students[name].append(grade)
            print(f"Grade {grade} added for {name}.")
        else:
            print("Grade must be between 0 and 100.")
    else:
        print(f"Student '{name}' not found.")

def get_average(name):
    """Calculate average grade for a student."""
    if name in students and students[name]:
        avg = sum(students[name]) / len(students[name])
        return round(avg, 2)
    return None

def get_letter_grade(avg):
    """Convert numeric average to letter grade."""
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"

def print_report():
    """Print full grade report for all students."""
    if not students:
        print("No students found.")
        return
    print("\n===== GRADE REPORT =====")
    for name, grades in students.items():
        if grades:
            avg = get_average(name)
            letter = get_letter_grade(avg)
            print(f"{name}: Grades={grades} | Avg={avg} | Letter={letter}")
        else:
            print(f"{name}: No grades yet.")
    print("========================\n")

def main():
    # Add students
    add_student("Alice")
    add_student("Bob")
    add_student("Charlie")

    # Add grades
    add_grade("Alice", 92)
    add_grade("Alice", 88)
    add_grade("Alice", 95)

    add_grade("Bob", 74)
    add_grade("Bob", 68)
    add_grade("Bob", 71)

    add_grade("Charlie", 55)
    add_grade("Charlie", 60)
    add_grade("Charlie", 58)

    # Print report
    print_report()

if __name__ == "__main__":
    main()
