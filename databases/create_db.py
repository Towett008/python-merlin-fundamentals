import sqlite3

# connects to db/ creates the db if it doesn't exist
conn =  sqlite3.connect('school.db')

# create a cursor refrence : to execute our SQL commands
cursor = conn.cursor()

# create a table for students 
cursor.execute(
    '''
    CREATE TABLE IF NOT EXISTS students(
        id  INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        grade TEXT

    )

    '''
)
#insert - create records into our tables : INSERT INTO SQL Statement
# ? placeholder preventing direct SQL Injection - prepared statements  

# cursor.execute(
#     'INSERT INTO students (name,age,grade) VALUES(?,?,?)',("Joseph", 20, "8th") # prevents sql injection
# )
# cursor.execute(
#     'INSERT INTO students (name,age,grade) VALUES(?,?,?)',("Jane", 20, "8th") # prevents sql injection
# )

# Update : UPDATE statements -> WHERE : -> Filtering keyword - Pick the unique field on filtering
cursor.execute(
    'UPDATE students SET grade = ?, age = ? WHERE id = ? ',('10th',"22", 3)
)

#DELETE : DELETE -> WHERE
cursor.execute(
    'DELETE FROM students WHERE id = ?',(2,)
)


#read Select a list .fetchall()
cursor.execute(
    'SELECT * FROM students '
)
rows = cursor.fetchall() # returns a list of tupple
for row in rows:
    print(row) # tuple

conn.commit() # saves changes to database

conn.close()  # close connection to the db