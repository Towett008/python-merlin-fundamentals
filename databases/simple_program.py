import sqlite3

DB_NAME = 'school.db'
# Connect to database
def connect_db():
    return sqlite3.connect(DB_NAME)
# Add student record
def add_student(name,age,grade):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute('INSERT INTO students (name, age, grade) VALUES (?,?,?)',(name, age, grade))
    conn.commit()
    conn.close()
# fetch all students
def read_student():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute('SELECT * FROM students')
    data = cur.fetchall()
    conn.close()
    return data
# UPDATE - modify existing records
def update_student(student_id, name=None, age=None, grade=None):
    conn =connect_db()
    cur = conn.cursor()
    cur.execute(
        'UPDATE students SET name = ?, age = ?, grade = ? WHERE id = ?',(name,age,grade,student_id)
    )
    conn.commit()
    conn.close()

#DELETE students record
def delete_students(student_id):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute('DELETE FROM students WHERE id = ?', (student_id,))
    conn.commit()
    conn.close() 

## extend this script to cover basis on update and deleting of records : create those functions 
# example usage
name = input("Enter Student name  ")
age = int(input("Enter students Age "))
grade = input("Enter students grade ")

add_student(name,age,grade)
print("Current students: ")
print(read_student())

#Update
student_id = int(input("Enter ID to uodate(0 to 100):  "))

if student_id !=0:
    new_name = input("New name:  ")
    new_age = int(input("New age:  "))
    new_grade = input("New garde: ")
    update_student(student_id,new_name,new_age,new_grade)

    print("After update:  ")
    print(read_student())


# Delete section
student_id = int(input("Enter ID to delete (0 to 100):  "))

if student_id != 0 :
    delete_students(student_id)

    print("After delete: ")
    print(read_student())
