def process_scores(students):
    averages = {}
    for name, scores in students.items():
        avg = round(sum(scores) / len(scores), 2)
        averages[name] = avg
    return averages


def classify_grades(averages):
    classified = {}

    for name, avg in averages.items():
        if avg >= 90:
            grade = "A"
        elif avg >= 75:
            grade = "B"
        elif avg >= 60:
            grade = "C"
        else:
            grade = "F"

        classified[name] = (avg, grade)

    return classified


def generate_report(classified, passing_avg=70):
    print("===== Student Grade Report =====")

    total = len(classified)
    passed = 0

    for name, (avg, grade) in classified.items():
        status = "PASS" if avg >= passing_avg else "FAIL"
        if status == "PASS":
            passed += 1

        print(f"{name} | Avg: {avg:.2f} | Grade: {grade} | Status: {status}")

    failed = total - passed

    print("===============================")
    print(f"Total Students : {total}")
    print(f"Passed : {passed}")
    print(f"Failed : {failed}")

    return passed


students = {
    "Alice": [85, 88, 90],
    "Bob": [60, 65, 62],
    "Clara": [95, 97, 96]
}

averages = process_scores(students)
classified = classify_grades(averages)
generate_report(classified)