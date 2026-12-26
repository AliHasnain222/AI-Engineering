# Student Result Analyzer
# Phase 1: Data Analysis

marks = [78, 85, 92, 45, 67, 39, 88]

def calculate_statistics(marks):
    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print("Total Students:", len(marks))
    print("Total Marks:", total)
    print("Average Marks:", round(average, 2))
    print("Highest Marks:", highest)
    print("Lowest Marks:", lowest)

calculate_statistics(marks)


def calculate_grade(mark):
    if mark >= 90:
        return "A+"
    elif mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 50:
        return "D"
    else:
        return "F"
print(calculate_grade(92))
print(calculate_grade(85))
print(calculate_grade(67))
print(calculate_grade(39))


def process_results(marks):
    passed = 0
    failed = 0

    for mark in marks:
        if mark >= 50:
            passed += 1
        else:
            failed += 1

    pass_percentage = (passed / len(marks)) * 100

    print("Passed Students:", passed)
    print("Failed Students:", failed)
    print("Pass Percentage:", round(pass_percentage, 2), "%")

process_results(marks)

def generate_report(marks):
    print("\n--- STUDENT PERFORMANCE REPORT ---")

    for index, mark in enumerate(marks, start=1):
        grade = calculate_grade(mark)

        if mark >= 50:
            status = "Pass"
        else:
            status = "Fail"

        print(f"Student {index}: {mark} | Grade: {grade} | {status}")

generate_report(marks)
