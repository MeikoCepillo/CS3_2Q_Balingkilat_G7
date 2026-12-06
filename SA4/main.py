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
        name = input("Enter student name: ")
        grade_section = input("Enter grade and section: ")

        try:
            class_no = int(input("Enter class number: "))
        except ValueError:
            print("ERROR: Class number must be a number.\n")
            continue

        student_id = input("Enter student ID: ").strip()

        if not student_id:
            print("ERROR: Student ID cannot be empty.\n")
            continue

        if dacm.getByID(student_id) is not None:
            print("ERROR: Student ID already exists.\n")
            continue

        attendance_stat = input("Enter initial attendance status (Present/Absent): ").strip().capitalize()
        while attendance_stat not in ("Present", "Absent"):
            print("Please enter either Present or Absent.")
            attendance_stat = input("Enter initial attendance status (Present/Absent): ").strip().capitalize()

        student = Student(name, grade_section, class_no, attendance_stat, student_id)
        dacm.add(student)

    elif action == "2":
        print("\n--- Get Student Presence ---")
        student_id = input("Enter student ID: ").strip()
        student = dacm.getByID(student_id)

        if student is None:
            print("Student not found.\n")
            continue

        print(f"Student: {student.name}")
        print(f"Current attendance: {student.getAttendance()}")

        update = input("Would you like to update attendance? (y/n): ").strip().lower()
        if update == "y":
            new_status = input("Enter new attendance status (Present/Absent): ").strip().capitalize()
            while new_status not in ("Present", "Absent"):
                print("Please enter either Present or Absent.")
                new_status = input("Enter new attendance status (Present/Absent): ").strip().capitalize()

            student.markAttendance(new_status)
            print("Attendance successfully updated.\n")
        else:
            print()
            
    elif action == "3":
        print("\n--- All Student Presence ---")
        students = dacm.getAll()

        if not students:
            print("No students have been added yet.\n")
        else:
            for student in students:
                print(student)
            print(f"\n{dacm.count()}\n")

    elif action == "4":
        print("\n--- Remove Student ---")
        student_id = input("Enter student ID to remove: ").strip()

        if dacm.removeByID(student_id):
            print("Student successfully removed.\n")
        else:
            print("Student not found.\n")


    elif action == "5":
        print("Thank you for using DACM!")
        break

    else:
        print("Invalid action. Please choose a number from 1 to 5.\n")
