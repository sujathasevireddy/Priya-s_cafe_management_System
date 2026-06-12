students = {}

def add_student():
    name = input("Enter name: ")
    marks = input("Enter marks: ")
    students[name] = marks

def display_students():
    for name, marks in students.items():
        print(name, ":", marks)

while True:
    print("1.Add 2.Display 3.Exit")
    choice = input("Enter choice: ")
    
    if choice == '1':
        add_student()
    elif choice == '2':
        display_students()
    elif choice == '3':
        break