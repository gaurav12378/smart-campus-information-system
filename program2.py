import os
import csv

# =========================
# GLOBAL DATA
# =========================
students = []
course_enrollments = {}
student_ids = []

# =========================
# MODULE 1
# =========================
def evaluate_grade(score):
    if score >= 90:
        return "A"
    elif score >= 75:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 40:
        return "D"
    else:
        return "F"

def register_student():
    name = input("Enter student name: ")

    try:
        score = float(input("Enter marks: "))
    except ValueError:
        print("Invalid marks!")
        return

    grade = evaluate_grade(score)
    student_id = 100 + len(students) + 1

    student = {
        "id": student_id,
        "name": name,
        "score": score,
        "grade": grade
    }

    students.append(student)
    student_ids.append(student_id)

    print("\nStudent Registered Successfully!")
    print(student)

# =========================
# MODULE 2
# =========================
def enroll_course():
    name = input("Enter student name: ")

    if not any(s["name"] == name for s in students):
        print("Student not found!")
        return

    courses = []

    while len(courses) < 5:
        course = input("Course Name (done to stop): ")

        if course.lower() == "done":
            break

        try:
            credits = int(input("Credits: "))
        except ValueError:
            print("Invalid credits")
            continue

        courses.append((course, credits))

    course_enrollments[name] = courses
    print("Enrollment Successful!")

# =========================
# MODULE 3
# =========================
def manage_records():
    print("\nStudent Records")

    for s in students:
        print(s)

    event_a = {"Priya", "Rahul", "Anita"}
    event_b = {"Rahul", "Anita", "Sneha"}

    print("\nSet Operations")
    print("Common:", event_a & event_b)
    print("Union:", event_a | event_b)
    print("Difference:", event_a - event_b)

# =========================
# MODULE 4
# =========================
def bubble_sort(arr):
    arr = arr[:]

    for i in range(len(arr)):
        for j in range(len(arr)-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

def sort_search():
    if not student_ids:
        print("No IDs available")
        return

    sorted_ids = bubble_sort(student_ids)

    print("Sorted IDs:", sorted_ids)

    target = int(input("Enter ID to search: "))

    pos = linear_search(sorted_ids, target)

    if pos != -1:
        print("ID Found at index", pos)
    else:
        print("ID Not Found")

# =========================
# MODULE 5
# =========================
def calculate_fee():
    tuition = float(input("Tuition Fee: "))
    hostel = float(input("Hostel Fee: "))
    transport = float(input("Transport Fee: "))

    total = tuition + hostel + transport

    print("Total Fee =", total)

# =========================
# MODULE 6
# =========================
def file_handling():
    filename = "student_records.txt"

    with open(filename, "w") as f:
        f.write("ID,Name,Marks\n")

        for s in students:
            f.write(f"{s['id']},{s['name']},{int(s['score'])}\n")

    print("Records saved successfully!")

    print("\nStored Records:")
    with open(filename, "r") as f:
        lines = f.readlines()

    for line in lines:
        print(line.strip())

    total_students = 0
    total_marks = 0
    highest_marks = -1
    top_student = ""

    for line in lines[1:]:  # Skip header
        data = line.strip().split(",")

        if len(data) < 3:
            continue

        marks = int(data[2])

        total_students += 1
        total_marks += marks

        if marks > highest_marks:
            highest_marks = marks
            top_student = data[1]

    if total_students > 0:
        avg_marks = total_marks / total_students

        print("\n----- REPORT -----")
        print("Total Students :", total_students)
        print("Average Marks  :", round(avg_marks, 2))
        print("Top Student    :", top_student)
        print("Highest Marks  :", highest_marks)

# =========================
# MODULE 7
# =========================
class MissingFileOrFolderError(Exception):
    pass

def directory_scan():
    path = input("Enter directory path: ")

    try:
        if not os.path.exists(path):
            raise FileNotFoundError("Directory not found")

        for root, dirs, files in os.walk(path):
            print("\n", root)

            for file in files:
                print("   ", file)

    except FileNotFoundError as e:
        print(e)

    except Exception as e:
        print(e)

# =========================
# MODULE 8
# =========================
def performance_analytics():
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import csv
    import os

    filename = "student_performance.csv"

    # Create demo CSV if it doesn't exist
    if not os.path.exists(filename):
        data = [
            ["Name", "Math", "Science", "English"],
            ["Priya", 88, 92, 85],
            ["Rahul", 75, 80, 70],
            ["Anita", 95, 89, 93],
            ["Kiran", 60, 72, 68],
            ["Sneha", 82, 78, 88]
        ]

        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(data)

        print("Demo CSV file created.")

    # Read CSV
    df = pd.read_csv(filename)

    print("\n===== STUDENT DATA =====")
    print(df)

    print("\n===== PANDAS SUMMARY =====")
    print(df.describe())

    # NumPy Analysis
    scores = df[["Math", "Science", "English"]].to_numpy()

    mean_scores = np.mean(scores, axis=0)
    median_scores = np.median(scores, axis=0)
    std_scores = np.std(scores, axis=0)

    subjects = ["Math", "Science", "English"]

    print("\n===== NUMPY ANALYSIS =====")

    for i in range(len(subjects)):
        print(
            f"{subjects[i]} -> "
            f"Mean: {mean_scores[i]:.2f}, "
            f"Median: {median_scores[i]:.2f}, "
            f"Std Dev: {std_scores[i]:.2f}"
        )

    print("\n===== TOP PERFORMERS =====")

    for subject in subjects:
        top_student = df.loc[df[subject].idxmax(), "Name"]
        top_marks = df[subject].max()

        print(f"{subject}: {top_student} ({top_marks})")

    # Graph 1
    plt.figure(figsize=(6, 4))
    plt.bar(subjects, mean_scores)
    plt.title("Average Scores Per Subject")
    plt.ylabel("Marks")
    plt.show()

    # Graph 2
    x = np.arange(len(df))
    width = 0.25

    plt.figure(figsize=(8, 5))

    plt.bar(x - width, df["Math"], width, label="Math")
    plt.bar(x, df["Science"], width, label="Science")
    plt.bar(x + width, df["English"], width, label="English")

    plt.xticks(x, df["Name"])
    plt.ylabel("Marks")
    plt.title("Student Performance Comparison")
    plt.legend()

    plt.show()

    
# =========================
# MAIN MENU
# =========================
def view_students():
    if not students:
        print("No students registered.")
        return

    print("\n===== STUDENT LIST =====")

    for student in students:
        print(
            f"ID: {student['id']}, "
            f"Name: {student['name']}, "
            f"Marks: {student['score']}, "
            f"Grade: {student['grade']}"
        )
while True:

    print("\n===== SMART CAMPUS INFORMATION SYSTEM =====")
    print("1. Student Registration")
    print("2. Course Enrollment")
    print("3. Student Records")
    print("4. Sorting & Searching")
    print("5. Fee Calculation")
    print("6. File Handling")
    print("7. Directory Scanning")
    print("8. Performance Analytics")
    print("9. View Students")
    print("0. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        register_student()

    elif choice == "2":
        enroll_course()

    elif choice == "3":
        manage_records()

    elif choice == "4":
        sort_search()

    elif choice == "5":
        calculate_fee()

    elif choice == "6":
        file_handling()

    elif choice == "7":
        directory_scan()

    elif choice == "8":
        performance_analytics()


    elif choice == "9":
        view_students()

    elif choice == "0":
        print("Goodbye!")
        break

    else:
        print("Invalid Choice!")