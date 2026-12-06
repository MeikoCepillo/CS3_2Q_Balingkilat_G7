# Ryan Meiko L. Cepillo

from Antonio import Student
from Maglaya import Attendance

dacm = Attendance()

while True:
    print("="*10, "Welcome to Daily Attendance Checker Monitor (DACM)", "="*10)
    print("1. Add Student")
    print("2. Get Student Presence")
    print("3. Get All Student Presence")
    print("4. Remove Student")
    print("5. Exit DACM")
    print("="*72)
  
    action = input("Please input an action: ")

    if action == "1":
        print("\n--- Add Student ---")
        name = input("Enter student name: ").strip()
        grade_section = input("Enter grade and section: ").strip()

        try:
            class_no = int(input("Enter class number: "))
        except ValueError:
            print("Invalid class number. Please enter a whole number.\n")
            continue

        student_id = input("Enter student ID: ").strip()
        if not student_id:
            print("Student ID cannot be empty.\n")
            continue

        attendance_stat = input("Enter attendance status (Present/Absent): ").strip().capitalize()
        while attendance_stat not in ("Present", "Absent"):
            print("Please enter Present or Absent.")
            attendance_stat = input("Enter attendance status (Present/Absent): ").strip().capitalize()

        student = Student(name, grade_section, class_no, attendance_stat, student_id)
        if students.add(student):
            print("Student record saved successfully.\n")


    elif action == "2":
        print("\n--- Get Student ---")
        student_id = input("Enter the student ID to search: ").strip()
        student = students.getByID(student_id)

        if student is not None:
            print(student)
            print()
        else:
            print("Student record not found.\n")
            
    elif action == "3":
        print("\n--- Get All Students ---")
        all_students = students.getAll()

        if all_students:
            for student in all_students:
                print(student)
            print()
        else:
            print("No student records found.\n")

    elif action == "4":
        print("\n--- Remove Student ---")
        student_id = input("Enter the student ID to remove: ").strip()

        if students.removeByID(student_id):
            print("Student record successfully removed.\n")
        else:
            print("Student record not found. Nothing was removed.\n")

    elif action == "5":
        print("Thank you for using DACM!")
        break

    else:
        print("Invalid action. Please choose a number from 1 to 5.\n")
