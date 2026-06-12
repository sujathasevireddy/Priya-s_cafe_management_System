import sqlite3

# Connect to database (creates file if not exists)
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    course TEXT,
    marks INTEGER
)
""")
conn.commit()

# ---------------- FUNCTIONS ---------------- #

def add_student():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")
    marks = int(input("Enter Marks: "))

    cursor.execute("INSERT INTO students (name, age, course, marks) VALUES (?, ?, ?, ?)",
                   (name, age, course, marks))
    conn.commit()
    print("✅ Student Added Successfully!\n")


def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    if not rows:
        print("⚠ No records found.\n")
        return

    print("\n--- Student Records ---")
    for row in rows:
        print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Course: {row[3]}, Marks: {row[4]}")
    print()


def search_student():
    name = input("Enter name to search: ")
    cursor.execute("SELECT * FROM students WHERE name LIKE ?", ('%' + name + '%',))
    rows = cursor.fetchall()

    if rows:
        for row in rows:
            print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Course: {row[3]}, Marks: {row[4]}")
    else:
        print("❌ Student not found.")
    print()


def update_student():
    student_id = int(input("Enter Student ID to update: "))
    
    name = input("Enter new name: ")
    age = int(input("Enter new age: "))
    course = input("Enter new course: ")
    marks = int(input("Enter new marks: "))

    cursor.execute("""
    UPDATE students 
    SET name=?, age=?, course=?, marks=? 
    WHERE id=?
    """, (name, age, course, marks, student_id))
    
    conn.commit()
    print("✅ Student Updated Successfully!\n")


def delete_student():
    student_id = int(input("Enter Student ID to delete: "))
    
    cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    
    print("🗑 Student Deleted Successfully!\n")


# ---------------- MENU ---------------- #

def menu():
    while True:
        print("====== STUDENT MANAGEMENT SYSTEM ======")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_student()
        elif choice == '5':
            delete_student()
        elif choice == '6':
            print("👋 Exiting...")
            break
        else:
            print("❌ Invalid choice!\n")


# Run program
menu()

# Close connection
conn.close()