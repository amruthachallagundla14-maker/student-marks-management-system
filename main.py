import sqlite3

db = sqlite3.connect("marks.db")
db.execute("CREATE TABLE IF NOT EXISTS students (roll TEXT PRIMARY KEY, name TEXT)")
db.execute("""CREATE TABLE IF NOT EXISTS marks (
    roll TEXT, subject TEXT, score INTEGER, PRIMARY KEY (roll, subject))""")

def find(roll):
    return db.execute("SELECT name FROM students WHERE roll = ?", (roll,)).fetchone()

def add_student():
    roll = input("Roll number: ").strip()
    name = input("Name: ").strip()
    if not roll or not name:
        print("Roll number and name are required")
    elif find(roll):
        print("That roll number already exists")
    else:
        with db:
            db.execute("INSERT INTO students VALUES (?, ?)", (roll, name))
        print("Student added")

def add_marks():
    roll = input("Roll number: ").strip()
    if not find(roll):
        print("Student not found")
        return
    subject = input("Subject: ").strip().title()
    score = input("Marks (0-100): ")
    if not subject or not score.isdecimal() or int(score) > 100:
        print("Enter a subject and marks from 0 to 100")
        return
    with db:
        db.execute("INSERT OR REPLACE INTO marks VALUES (?, ?, ?)", (roll, subject, int(score)))
    print("Marks saved")

def view_result():
    roll = input("Roll number: ").strip()
    student = find(roll)
    if not student:
        print("Student not found")
        return
    rows = db.execute("SELECT subject, score FROM marks WHERE roll = ?", (roll,)).fetchall()
    if not rows:
        print("No marks added yet")
        return
    print("\nName:", student[0])
    for subject, score in rows:
        print(subject, "-", score)
    total = sum(score for _, score in rows)
    percent = total / len(rows)
    grade = "A" if percent >= 90 else "B" if percent >= 75 else "C" if percent >= 60 else "D" if percent >= 40 else "F"
    print(f"Total: {total}  Percentage: {percent:.2f}  Grade: {grade}")

def delete_student():
    roll = input("Roll number: ").strip()
    if not find(roll):
        print("Student not found")
        return
    with db:
        db.execute("DELETE FROM marks WHERE roll = ?", (roll,))
        db.execute("DELETE FROM students WHERE roll = ?", (roll,))
    print("Student deleted")

actions = {"1": add_student, "2": add_marks, "3": view_result, "4": delete_student}

while True:
    print("\n1.Add student  2.Add/update marks  3.View result  4.Delete student  5.Exit")
    choice = input("Choose: ")
    if choice == "5":
        break
    if choice in actions:
        actions[choice]()
    else:
        print("Invalid choice")