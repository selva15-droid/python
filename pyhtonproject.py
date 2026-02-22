# Student Mark Grade Calculator

# ---------- Member 1 ----------
def get_student_details():
    name = input("Enter student name: ")
    marks = []
    for i in range(1, 6):
        mark = int(input(f"Enter mark {i}: "))
        marks.append(mark)
    return name, marks


# ---------- Member 2 ----------
def calculate_total_and_average(marks):
    total = sum(marks)
    average = total / len(marks)
    return total, average


# ---------- Member 3 ----------
def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"


# ---------- Member 4 ----------
def calculate_result(marks):
    for mark in marks:
        if mark < 40:
            return "Fail"
    return "Pass"


# ---------- Member 5 ----------
def display_result(name, total, avg, grade, result):
    print("\n--- Student Result ---")
    print("Name     :", name)
    print("Total    :", total)
    print("Average  :", avg)
    print("Grade    :", grade)
    print("Result   :", result)
    print("----------------------")


# ---------- Main Program ----------
while True:
    name, marks = get_student_details()
    total, avg = calculate_total_and_average(marks)
    grade = calculate_grade(avg)
    result = calculate_result(marks)
    display_result(name, total, avg, grade, result)

    choice = input("\nDo you want to enter another student? (yes/no): ")
    if choice.lower() != "yes":
        break

