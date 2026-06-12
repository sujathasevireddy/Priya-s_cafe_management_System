# Simple Bootcamp Tracker

students = {}

# Add student
def add_student():
    name = input("Enter name: ")
    students[name] = {
        "scores": [],
        "skills": []
    }
    print("Student added!")

# Add score
def add_score():
    name = input("Enter name: ")
    
    if name in students:
        score = int(input("Enter score: "))
        students[name]["scores"].append(score)
        print("Score added!")
    else:
        print("Student not found!")

# Add skill
def add_skill():
    name = input("Enter name: ")
    
    if name in students:
        skill = input("Enter skill: ")
        students[name]["skills"].append(skill)
        print("Skill added!")
    else:
        print("Student not found!")

# View student
def view_student():
    name = input("Enter name: ")
    
    if name in students:
        print("\nDetails:")
        print("Scores:", students[name]["scores"])
        print("Skills:", students[name]["skills"])
    else:
        print("Student not found!")

# Main menu
while True:
    print("\n1. Add Student")
    print("2. Add Score")
    print("3. Add Skill")
    print("4. View Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        add_score()
    elif choice == "3":
        add_skill()
    elif choice == "4":
        view_student()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")