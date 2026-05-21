# Student Records Manager

A command-line app to manage student records and grades using Python.

---

## Features
- Add / View / Update / Delete student records
- Data saved automatically in CSV format
- Unit tested with pytest + GitHub Actions CI

---

## Setup

```bash
git clone https://github.com/niraj-26/Student_Records_Manager.git
cd student-records
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
python main.py
```

---

## Usage

```
=== Student Records Manager ===
1. Add Student
2. View Students
3. Update Grade
4. Delete Student
5. Exit
```

Data is saved to `students.csv` automatically on exit.

---

## Run Tests

```bash
pip install pytest
pytest tests/ -v
```

---

## Project Structure

```
student_records/
├── student.py        # Student class
├── file_handler.py   # CSV save/load
├── main.py           # App logic & menu
└── tests/
    └── test_students.py
```

---

## Author
Made by Neeraj Kumar Gupta