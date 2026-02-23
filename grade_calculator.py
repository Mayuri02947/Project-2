# Student Grade Calculator

def calculate_grade(marks):
    """Function to calculate grade and message based on marks"""
    if 90 <= marks <= 100:
        return "A", "Excellent Work! Keep shining! "
    elif 80 <= marks <= 89:
        return "B", "Very Good! Keep it up! "
    elif 70 <= marks <= 79:
        return "C", "Good job! You can do even better! "
    elif 60 <= marks <= 69:
        return "D", "You passed! Work a little harder next time! "
    else:
        return "F", "Don’t give up! Try again and improve! "


def get_valid_marks():
    """Function to validate marks input (0–100 only)"""
    while True:
        try:
            marks = float(input("Enter marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("❌ Marks must be between 0 and 100. Please try again.")
        except ValueError:
            print("❌ Invalid input! Please enter a numeric value.")


def main():
    print(" STUDENT GRADE CALCULATOR")
    print("-" * 30)

    name = input("Enter student name: ").strip()
    marks = get_valid_marks()

    grade, message = calculate_grade(marks)

    print("\n RESULT FOR", name.upper())
    print("-" * 30)
    print(f"Marks: {marks}/100")
    print(f"Grade: {grade}")
    print(f"Message: {message}")


# Run the program
if __name__ == "__main__":
    main()
