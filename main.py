import sqlite3

connection = sqlite3.connect("student.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS student (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  age  INTEGER,
  email TEXT UNIQUE)
   """)
connection.commit()

def add_student(st_name, st_age, st_email):
  try:
    cursor.execute("""
      INSERT INTO student (name, age, email) VALUES
        (?, ?, ?)
      """ , (st_name, st_age, st_email))
    connection.commit()
  except sqlite3.IntegrityError:
    print("integrity error")

def show_students():
  cursor.execute(
      "SELECT * FROM student"
    )
  result = cursor.fetchall()
  print(result)


def find_student(st_id):
  cursor.execute("SELECT * FROM student WHERE id =?",
  (st_id,)
  )
  result = cursor.fetchone()
  return result
  

def update_student(st_id, st_age, st_email):
  cursor.execute(
    "UPDATE student SET age =? , email=? WHERE id=?"
    ,(st_age, st_email, st_id)
  )
  row_num = cursor.rowcount
  connection.commit()
  return row_num

def delete_student(st_id):
  cursor.execute(
    "DELETE FROM student WHERE id =?",
    (st_id,)
  )
  row_num = cursor.rowcount
  connection.commit()
  return row_num

add_student("Sara", 24, "sara@email.com")
add_student("Ali", 27, "ss1212@gmail.com")


student = find_student(100)
if student is not None:
  print(student)
else:
  print("not found")

updatedID_1= update_student(1, 32, "ss1212@gmail.com")
if updatedID_1 >0:
    print("student's info has been updated")
else:
    print("student not found")

updatedID_2= update_student(100, 35, "Lido@gmail.com")
if updatedID_2 >0:
    print("student's info has been updated")
else:
    print("student not found")

deleted = delete_student(2)
if deleted>0:
  print("student deleted")
else:
  print("student not found")

show_students()


cursor.close()
connection.close()