def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def analyze_student():
    name = input("Enter student name: ")

    marks = []

    for i in range(5):
        mark = int(input("Enter subject mark: "))
        marks.append(mark)

    total = sum(marks)
    average = total / 5
    grade = calculate_grade(average)

    if all(mark >= 35 for mark in marks):
        result = "Pass"
    else:
        result = "Fail"

    # Store student details in a dictionary
    student = {
        "Name": name,
        "Marks": marks,
        "Total": total,
        "Average": average,
        "Grade": grade,
        "Result": result
    }

    return student


# Main program
student = analyze_student()

print("\n--- Student Report ---")
for key, value in student.items():
    print(key, ":", value)