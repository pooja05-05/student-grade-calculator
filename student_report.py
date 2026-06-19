def generate_report(name, marks):
    total = sum(marks)
    average = total / len(marks)

    print("\n===== Student Report =====")
    print("Name:", name)
    print("Subjects:", len(marks))
    print("Total:", total)
    print("Average:", round(average, 2))

    if average >= 90:
        print("Remark: Excellent")
    elif average >= 75:
        print("Remark: Very Good")
    elif average >= 50:
        print("Remark: Good")
    else:
        print("Remark: Needs Improvement")