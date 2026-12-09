import mysql.connector


# Database Connection
def connect_db():
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="school"
        )
        return db

    except mysql.connector.Error as e:
        print("Database Connection Error:", e)
        return None


# Display Menu
def menu():
    while True:
        print("\n====== STUDENT MANAGEMENT SYSTEM ======")
        print("1. Add Record")
        print("2. Update Record")
        print("3. Delete Record")
        print("4. Display Records")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            adddata()

        elif choice == "2":
            updatedata()

        elif choice == "3":
            deldata()

        elif choice == "4":
            fetchdata()

        elif choice == "5":
            print("Thank you! Exiting program...")
            break

        else:
            print("Invalid choice! Please enter 1 to 5.")


# Add Student Record
def adddata():
    db = connect_db()

    if db is None:
        return

    cursor = None

    try:
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))
        stream = input("Enter stream: ")
        rollno = int(input("Enter roll number: "))
        grade = input("Enter grade: ")
        classno = int(input("Enter class: "))

        cursor = db.cursor()

        sql = """
        INSERT INTO student
        (Name, Marks, Stream, RollNo, Grade, Class)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (name, marks, stream, rollno, grade, classno)

        cursor.execute(sql, values)
        db.commit()

        print("Record added successfully!")

    except ValueError:
        print("Please enter valid numeric values for marks, roll number and class.")

    except mysql.connector.Error as e:
        db.rollback()
        print("Error adding record:", e)

    finally:
        if cursor:
            cursor.close()
        db.close()


# Update Student Record
def updatedata():
    db = connect_db()

    if db is None:
        return

    cursor = None

    try:
        name = input("Enter student name to update: ")
        marks = int(input("Enter new marks: "))

        cursor = db.cursor()

        sql = "UPDATE student SET Marks = %s WHERE Name = %s"

        cursor.execute(sql, (marks, name))
        db.commit()

        if cursor.rowcount > 0:
            print("Record updated successfully!")
        else:
            print("No matching student record found.")

    except ValueError:
        print("Please enter valid marks.")

    except mysql.connector.Error as e:
        db.rollback()
        print("Error updating record:", e)

    finally:
        if cursor:
            cursor.close()
        db.close()


# Delete Student Record
def deldata():
    db = connect_db()

    if db is None:
        return

    cursor = None

    try:
        name = input("Enter student name to delete: ")

        confirm = input("Are you sure you want to delete this record? (y/n): ")

        if confirm.lower() != "y":
            print("Deletion cancelled.")
            return

        cursor = db.cursor()

        sql = "DELETE FROM student WHERE Name = %s"

        cursor.execute(sql, (name,))
        db.commit()

        if cursor.rowcount > 0:
            print("Record deleted successfully!")
        else:
            print("No matching student record found.")

    except mysql.connector.Error as e:
        db.rollback()
        print("Error deleting record:", e)

    finally:
        if cursor:
            cursor.close()
        db.close()


# Display Student Records
def fetchdata():
    db = connect_db()

    if db is None:
        return

    cursor = None

    try:
        cursor = db.cursor()

        sql = "SELECT * FROM student ORDER BY RollNo"

        cursor.execute(sql)

        results = cursor.fetchall()

        if not results:
            print("No student records found.")

        else:
            print("\n========== STUDENT RECORDS ==========")

            for record in results:
                print("------------------------------------")
                print("Name      :", record[0])
                print("Marks     :", record[1])
                print("Stream    :", record[2])
                print("Roll No   :", record[3])
                print("Grade     :", record[4])
                print("Class     :", record[5])

            print("------------------------------------")

    except mysql.connector.Error as e:
        print("Error fetching records:", e)

    finally:
        if cursor:
            cursor.close()
        db.close()


# Main Program
if __name__ == "__main__":
    menu()