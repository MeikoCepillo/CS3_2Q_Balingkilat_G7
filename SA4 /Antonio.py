class Student:
    def __init__(self, name: str, grade_section: str, class_no: int, attendance_stat: str, student_id: str):
        self.name = name
        self.grade_section = grade_section
        self.class_no = class_no
        self.attendance_stat = attendance_stat
        self.student_id = student_id

    def markAttendance(self, stat: str):
        self.attendance_stat = stat

    def getAttendance(self):
        return self.attendance_stat

    def __str__(self):
         return f"{self.class_no} - {self.name} ({self.grade_section}) : | {self.attendance_stat} | Student ID: {self.student_id}"
