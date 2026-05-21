from student import Student
from file_handler import save_students, load_students
import os

def test_student_creation():
    s = Student("S001", "Rahul", "A")
    assert s.name == "Rahul"
    assert s.grade == "A"
    assert s.student_id == "S001"

def test_student_str():
    s = Student("S001", "Rahul", "A")
    result = str(s)
    assert "Rahul" in result
    assert "S001" in result

def test_save_and_load(tmp_path, monkeypatch):
    # Use a temporary file so we don't mess with real data
    import file_handler
    monkeypatch.setattr(file_handler, "FILE_NAME", str(tmp_path / "test.csv"))
    
    students = [Student("S001", "Rahul", "A"), Student("S002", "Priya", "B")]
    save_students(students)
    loaded = load_students()
    
    assert len(loaded) == 2
    assert loaded[0].name == "Rahul"
    assert loaded[1].grade == "B"