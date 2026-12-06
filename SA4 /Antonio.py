class Student:
    def __init__(self, name: str, grade_section: str, class_no: int, attendance_stat: str, student_id: str, attendance_records = {}):
        self.name = name
        self.grade_section = grade_section
        self.class_no = class_no
        self.attendance_stat = attendance_stat
        self.student_id = student_id
        self.attendance_records = attendance_records


    def markAttendance(self, attendance_date: str, stat: str):
        self.attendance_records[attendance_date] = stat
        self.attendance_stat = stat

    def getAttendance(self, attendance_date: str):
        return self.attendance_records.get(attendance_date, "Not Marked")

    def __str__(self):
         return f"{self.class_no} - {self.name} ({self.grade_section}) : | {self.attendance_stat} | Student ID: {self.student_id}"
