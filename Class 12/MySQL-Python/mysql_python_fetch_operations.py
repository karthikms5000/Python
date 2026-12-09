import mysql.connector

# Establish connection with MySQL database
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="",
    database="school"
)

mycursor = mydb.cursor()

# 1. Display all records using fetchall()
print("\n1. Displaying all records:")
mycursor.execute("SELECT * FROM student")
myrecords = mycursor.fetchall()

for x in myrecords:
    print(x)


# 2. Display total number of records along with all records
print("\n2. Total number of records:")
mycursor.execute("SELECT * FROM student")
myrecords = mycursor.fetchall()

no_rec = len(myrecords)         # Actual method : print("Total records found:", mycursor.rowcount)
print("Total no. of records found are:", no_rec)

for x in myrecords:
    print(x)


# 3. Display records individually instead of tuples
print("\n3. Displaying records individually:")
mycursor.execute("SELECT * FROM student")
myrecords = mycursor.fetchall()

no_rec = len(myrecords)
print("Total no. of records found are:", no_rec)

for rno, nm, age, city, mrks in myrecords:
    print(rno, nm, age, city, mrks)


# 4. Display one record using fetchone()
print("\n4. Displaying one record using fetchone():")
mycursor.execute("SELECT * FROM student")
myrecord = mycursor.fetchone()

print(myrecord)


# 5. Display 3 records using fetchmany(3)
print("\n5. Displaying 3 records using fetchmany(3):")
mycursor.execute("SELECT * FROM student")
myrecords = mycursor.fetchmany(3)

no_rec = len(myrecords)
print("Total records fetched are:", no_rec)

for row in myrecords:
    print(row)


# 6. Implement SELECT statement using WHERE clause
print("\n6. Displaying records of students from Delhi:")
mycursor.execute(
    "SELECT name, age, marks FROM student WHERE city = 'Delhi'"
)

myrecords = mycursor.fetchall()

for x in myrecords:
    print(x)


# Close cursor and database connection
mycursor.close()
mydb.close()