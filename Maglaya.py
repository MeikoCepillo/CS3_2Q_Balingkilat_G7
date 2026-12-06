#Maglaya.py
class Attendance:
    def __init__(self,name="PSHS- CLCCFZ Attendance"):
        self.name = name
        self.attendance = []

    def add(self,student):
        self.attendance.append(student)
        print("\nStudent successfully added\n")

    def getByTitle(self,name):
        for student in self.attendance:
            if student.name.lower() == name.lower():
                return student
        return None

    def getAll(self):
        print("PSHS-CLCCFZ Attendance Checking")
        return self.attendance

    def removeByTitle(self,name):
        for i, student in enumerate(self.attendance):
            if student.name.lower() == name.lower():
                del self.attendance[i]
                return True
        return False

    def count():
        return f"Student count: {len(self.attendance)}"
