# Student Grade Calculator Program

def get_average(marks):
    total = sum(marks)
    average = total / len(marks)
    return average


def get_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "Fail"


def display_result(name, avg, grade):
    print("\n--- Result ---")
    print("Student Name:", name)
    print("Average Marks:", avg)
    print("Grade:", grade)


def main():
    name = input("Enter student name: ")

    marks = []
    for i in range(3):
        mark = float(input(f"Enter mark {i+1}: "))
        marks.append(mark)

    avg = get_average(marks)
    grade = get_grade(avg)

    display_result(name, avg, grade)


main()