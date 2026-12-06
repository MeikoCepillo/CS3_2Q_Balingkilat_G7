#Maglaya.py
class Attendance:
    def __init__(self,name="PSHS- CLCCFZ Attendance"):
        self.name = name
        self.attendance = []

    def add(self,student):
        if self.getByID(student.student_id) is not None:
            print("ERROR: Student ID Already exists/nStudent's attendance is recorded")
            return False
            
        self.attendance.append(student)
        print("\nStudent successfully added\n")
        return True

    def getByID(self,student_id):
        for student in self.attendance:
            if student.student_id == student_id:
                return student
        return None

    def getAll(self):
        print("PSHS-CLCCFZ Attendance Checking")
        return self.attendance

    def removeByID(self,student_id):
        student = self.getByID(student_id)
        for i, student in enumerate(self.attendance):
            if student.student_id == student_id:
                del self.attendance[student]
                return True
        return False
        
        if student is not None:
            self.attendance.remove(student)
            return True
        return False

    def count(self):
        return f"Student count: {len(self.attendance)}"
