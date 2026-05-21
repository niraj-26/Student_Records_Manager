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

def main():
    while True:
        print("\n=== Student Records Manager ===")
        print("1. Add Student")
        print("2. View Students")
        print("3. Exit")
        
        choice = input("Enter choice: ").strip()
        
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            save_students(students)  # Save before exiting
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()