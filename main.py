from student import Student
from file_handler import save_students, load_students

# students = []  # This holds all student objects in memory
students = load_students()  # Load existing student data from the file

def add_student():
    print("\n--- Add New Student ---")
    
    student_id = input("Enter Student ID: ").strip()
    name = input("Enter Name: ").strip()
    
    try:
        grade = input("Enter Grade (A/B/C/D/F): ").strip().upper()
        if grade not in ["A", "B", "C", "D", "F"]:
            raise ValueError("Invalid grade entered")
    except ValueError as e:
        print(f"Error: {e}")
        return  # Stop the function here, don't add bad data
    
    student = Student(student_id, name, grade)
    students.append(student)
    print(f"Student '{name}' added successfully.")

def view_students():
    print("\n--- All Students ---")
    
    if not students:
        print("No students found.")
        return
    
    for student in students:
        print(student)  # This calls __str__ automatically


def update_grade():
    print("\n--- Update Grade ---")
    student_id = input("Enter Student ID to update: ").strip()
    
    # Search for the student
    found = None
    for student in students:
        if student.student_id == student_id:
            found = student
            break
    
    if not found:
        print(f"Error: No student with ID '{student_id}' found.")
        return
    
    new_grade = input(f"Enter new grade for {found.name}: ").strip().upper()
    if new_grade not in ["A", "B", "C", "D", "F"]:
        print("Invalid grade.")
        return
    
    found.grade = new_grade
    print(f"Grade updated for {found.name}.")

def delete_student():
    print("\n--- Delete Student ---")
    student_id = input("Enter Student ID to delete: ").strip()
    
    original_count = len(students)
    students[:] = [s for s in students if s.student_id != student_id]
    
    if len(students) < original_count:
        print("Student deleted.")
    else:
        print(f"No student with ID '{student_id}' found.")



def main():
    while True:
        print("\n=== Student Records Manager ===")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Grade")
        print("4. Delete Student")
        print("5. Exit")
        
        choice = input("Enter choice: ").strip()
        
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_grade()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            save_students(students)  # Save before exiting
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()