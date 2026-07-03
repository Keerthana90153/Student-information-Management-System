import mysql.connector
# Database Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root123",   # Replace with your MySQL password
    database="StudentsInformationSystem"
)
cursor = conn.cursor()

# ---------------- Add Student ----------------
def add_student():
    name = input("Enter Student Name: ")
    email = input("Enter Email: ")
    phone = input("Enter Phone Number: ")

    sql = """
    INSERT INTO Students(student_name, student_email, phone_number)
    VALUES (%s, %s, %s)
    """

    values = (name, email, phone)

    cursor.execute(sql, values)
    conn.commit()

    print("Student added successfully!")


# ---------------- View Students ----------------
def view_students():
    cursor.execute("SELECT * FROM Students")
    records = cursor.fetchall()

    print("\n----- Student Records -----")

    for row in records:
        print(row)


# ---------------- Search Student ----------------
def search_student():
    student_id = int(input("Enter Student ID: "))

    sql = "SELECT * FROM Students WHERE student_id = %s"
    cursor.execute(sql, (student_id,))

    record = cursor.fetchone()

    if record:
        print(record)
    else:
        print("Student not found.")


# ---------------- Update Student Email ----------------
def update_student():
    student_id = int(input("Enter Student ID: "))
    new_email = input("Enter New Email: ")

    sql = """
    UPDATE Students
    SET email = %s
    WHERE student_id = %s
    """

    cursor.execute(sql, (new_email, student_id))
    conn.commit()

    print("Student updated successfully!")


# ---------------- Delete Student ----------------
def delete_student():
    student_id = int(input("Enter Student ID to delete: "))

    sql = "DELETE FROM Students WHERE student_id = %s"

    cursor.execute(sql, (student_id,))
    conn.commit()

    print("Student deleted successfully!")


# ---------------- Enroll Student ----------------
def enroll_student():
    student_id = int(input("Enter Student ID: "))
    course_id = int(input("Enter Course ID: "))


    sql = """
    INSERT INTO Enrollments(student_id, course_id)
    VALUES (%s,%s)
    """
    
    cursor.execute(sql, (student_id, course_id))
    conn.commit()

    print("Enrollment successful!")


# ---------------- Add Grade ----------------
def add_grade():
    student_id = int(input("Enter Student ID: "))
    course_id = int(input("Enter Course ID: "))
    grade = input("Enter Grade (A/B/C/D/F): ")

    sql = """
    INSERT INTO Grades(student_id, course_id, grade)
    VALUES (%s, %s, %s)
    """

    cursor.execute(sql,(student_id, course_id, grade))
    conn.commit()

    print("Grade added successfully!")


# ---------------- Add Attendance ----------------
def add_attendance():
    student_id = int(input("Enter Student ID: "))
    course_id = int(input("Enter Course ID: "))
    attendance_date = input("Enter Date (YYYY-MM-DD): ")
    status = input("Enter Status (Present/Absent): ")

    sql = """
    INSERT INTO Attendance(student_id, course_id, attendance_date, status)
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(sql, (student_id, course_id, attendance_date, status))
    conn.commit()

    print("Attendance added successfully!")


# ---------------- View Student Report ----------------
def student_report():

    sql = """
    SELECT s.student_id,
           s.student_name,
           c.course_name,
           g.grade
    FROM Students s
    JOIN Grades g ON s.student_id = g.student_id
    JOIN Courses c ON g.course_id = c.course_id
    """

    cursor.execute(sql)
    records = cursor.fetchall()

    print("\n----- Student Report -----")

    for row in records:
        print(row)


# ---------------- Main Menu ----------------
while True:

    print("\n===== STUDENT INFORMATION SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Enroll Student in Course")
    print("7. Add Grade")
    print("8. Add Attendance")
    print("9. View Student Report")
    print("10. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        enroll_student()

    elif choice == "7":
        add_grade()

    elif choice == "8":
        add_attendance()

    elif choice == "9":
        student_report()

    elif choice == "10":
        print("Program Closed")
        break

    else:
        print("Invalid Choice")

# Close Connection
cursor.close()
conn.close()