import json
import os

DATABASE = "students.json"


def load_students():
    if os.path.exists(DATABASE):
        with open(DATABASE, "r") as file:
            return json.load(file)
    return []


def save_students(students):
    with open(DATABASE, "w") as file:
        json.dump(students, file, indent=4)


def add_student(students):
    student = {
        "id": max([s["id"] for s in students], default=1000) + 1,
        "name": input("Student name: "),
        "course": input("Course: "),
        "marks": float(input("Marks: "))
    }

    students.append(student)
    save_students(students)
    print("Student registered successfully!")


def view_students(students):
    if not students:
        print("No student records found!")
        return

    for student in students:
        print(student)


def search_student(students):
    sid = input("Enter student ID: ")

    for student in students:
        if str(student["id"]) == sid:
            print("Record found:", student)
            return

    print("Student not found!")


def delete_student(students):
    sid = input("Enter student ID to delete: ")
    updated = [s for s in students if str(s["id"]) != sid]

    if len(updated) == len(students):
        print("Student not found!")
    else:
        students[:] = updated
        save_students(students)
        print("Record deleted successfully!")


def main():
    students = load_students()

    while True:
        print("\n====== STUDENT MANAGEMENT SYSTEM ======")
        print("1. Register student")
        print("2. View all students")
        print("3. Search student")
        print("4. Delete student")
        print("5. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            print("System closed")
            break
        else:
            print("Invalid selection!")


if __name__ == "__main__":
    main()
     