import csv
import os
from student import Student

FILE_NAME = "students.csv"

def save_students(students):
    with open(FILE_NAME, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["student_id", "name", "grade"])  # Header row
        for student in students:
            writer.writerow([student.student_id, student.name, student.grade])
    print("Data saved.")

def load_students():
    students = []
    
    if not os.path.exists(FILE_NAME):
        return students  # File doesn't exist yet, return empty list
    
    with open(FILE_NAME, mode="r") as file:
        reader = csv.DictReader(file)  # Reads rows as dictionaries
        for row in reader:
            student = Student(row["student_id"], row["name"], row["grade"])
            students.append(student)
    
    return students