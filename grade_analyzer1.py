# Task 1 – Process the Scores
def process_scores(students):
    averages = {}

    for name, scores in students.items():
        avg = round(sum(scores) / len(scores), 2)
        averages[name] = avg

    return averages


# Task 2 – Classify the Grades
def classify_grades(averages):

    # grading thresholds inside function
    A = 90
    B = 75
    C = 60

    classified = {}

    for name, avg in averages.items():

        if avg >= A:
            grade = "A"
        elif avg >= B:
            grade = "B"
        elif avg >= C:
            grade = "C"
        else:
            grade = "F"

        classified[name] = (avg, grade)

    return classified


# Task 3 – Generate the Report
def generate_report(classified, passing_avg=70):

    passed = 0
    failed = 0

    print("===== Student Grade Report =====")

    for name, data in classified.items():

        avg, grade = data

        status = "PASS" if avg >= passing_avg else "FAIL"

        if status == "PASS":
            passed += 1
        else:
            failed += 1

        print(f"{name:<8} | Avg: {avg:.2f} | Grade: {grade} | Status: {status}")

    total = len(classified)

    print("===============================")
    print(f"Total Students : {total}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")

    return passed


# Main Program

students = {
    "Alice": [85, 90, 84],
    "Bob": [60, 65, 62],
    "Clara": [95, 97, 96]
}

averages = process_scores(students)

classified = classify_grades(averages)

generate_report(classified)