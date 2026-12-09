import mysql.connector

def menu():
    while True:
        print("\n1. Add Record")
        print("2. Update Record")
        print("3. Delete Record")
        print("4. Display Records")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            adddata()
        elif choice == 2:
            updatedata()
        elif choice == 3:
            deldata()
        elif choice == 4:
            fetchdata()
        elif choice == 5:
            print("Exiting")
            break
        else:
            print("Wrong input")


def fetchdata():
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            passwd="",
            database="school"
        )
        cursor = db.cursor()
        cursor.execute("SELECT * FROM student")

        results = cursor.fetchall()

        for x in results:
            print(x)

        db.close()

    except Exception as e:
        print("Error: unable to fetch data", e)


def adddata():
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            passwd="",
            database="school"
        )

        cursor = db.cursor()

        cursor.execute("INSERT INTO student VALUES ('Ritu', 4000, 'Science', 345, 'B', 11)")
        cursor.execute("INSERT INTO student VALUES ('Ankush', 6000, 'Commerce', 445, 'A', 12)")
        cursor.execute("INSERT INTO student VALUES ('Pihu', 3566, 'Humanities', 446, 'A', 11)")
        cursor.execute("INSERT INTO student VALUES ('Tinku', 5900, 'Science', 545, 'A+', 12)")

        db.commit()

        print("Records added")
        db.close()

    except Exception as e:
        print(e)


def updatedata():
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            passwd="",
            database="school"
        )

        cursor = db.cursor()

        sql = "UPDATE student SET Marks = 5000 WHERE Name = 'Ritu'"
        cursor.execute(sql)

        db.commit()

        print("Record Updated")
        db.close()

    except Exception as e:
        print(e)


def deldata():
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            passwd="",
            database="school"
        )

        cursor = db.cursor()

        sql = "DELETE FROM student WHERE Name = 'Ritu'"
        cursor.execute(sql)

        db.commit()

        print("Record Deleted")
        db.close()

    except Exception as e:
        print(e)


menu()