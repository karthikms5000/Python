import mysql.connector

# Connect to MySQL
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd=""
)

mycursor = mydb.cursor()

# 1. Create database
mycursor.execute("CREATE DATABASE IF NOT EXISTS school")
print("Database created successfully")

# 2. Display all databases
mycursor.execute("SHOW DATABASES")

print("\nDatabases:")
for x in mycursor:
    print(x)

# 3. Connect to school database
mydb.database = "school"

# 4. Create student table
mycursor.execute("""
CREATE TABLE IF NOT EXISTS student (
    Rollno INT(3) PRIMARY KEY,
    Name VARCHAR(15),
    age INTEGER,
    city CHAR(8)
)
""")
print("\nStudent table created successfully")

# 5. Check whether table exists
mycursor.execute("SHOW TABLES")

print("\nTables in school database:")
for x in mycursor:
    print(x)

# 6. Add a new column marks
mycursor.execute("""
ALTER TABLE student
ADD COLUMN IF NOT EXISTS marks INT(3)
""")
print("\nMarks column added successfully")

# 7. Display modified table structure
mycursor.execute("DESC student")

print("\nModified table structure:")
for x in mycursor:
    print(x)

# 8. Insert multiple student records
sql = """
INSERT INTO student
(Rollno, Name, age, city, marks)
VALUES
(1, 'Tarun', 23, 'Mumbai', 398),
(2, 'Pooja', 21, 'Chail', 390),
(3, 'Radhika', 18, 'Shimla', 388),
(4, 'Sonia', 24, 'Goa', 300),
(5, 'Vinay', 25, 'Pune', 410),
(10, 'Shaurya', 15, 'Delhi', 345)
"""

mycursor.execute(sql)
mydb.commit()

print("\n", mycursor.rowcount, "Records Inserted")

# Close connection
mycursor.close()
mydb.close()