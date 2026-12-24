employees = []


def push():
    emp_id = input("Enter Employee ID: ").strip()

    if not emp_id:
        print("Employee ID cannot be empty!")
        return

    # Check for duplicate Employee ID
    for emp in employees:
        if emp[0] == emp_id:
            print("Employee ID already exists!")
            return

    name = input("Enter Employee Name: ").strip()

    if not name:
        print("Employee Name cannot be empty!")
        return

    employees.append((emp_id, name))
    print("Employee record added successfully!")


# Function to POP an employee record
def pop():
    if not employees:
        print("Stack Underflow! Stack is Empty.")
        return

    confirm = input("Do you want to delete the top record (y/n)? ")

    if confirm.lower().strip() == "y":
        emp = employees.pop()
        print("Deleted Employee:", emp[0], emp[1])
    else:
        print("Deletion cancelled.")


# Function to DISPLAY all employee records from top to bottom
def display():
    if not employees:
        print("Stack is Empty!")
        return

    print("\nEmployee Records")
    print("--------------------------------")

    for emp in reversed(employees):
        print("Employee ID:", emp[0], "| Employee Name:", emp[1])

    print("--------------------------------")
    print("Total Employees:", len(employees))


# Function to PEEK at the topmost employee
def peek():
    if not employees:
        print("Stack is Empty!")
    else:
        emp = employees[-1]
        print("Topmost Employee Record:")
        print("Employee ID:", emp[0])
        print("Employee Name:", emp[1])


# Function to COUNT employee records
def count():
    print("Total Employee Records:", len(employees))


# Function to SEARCH for an employee
def search():
    emp_id = input("Enter Employee ID to search: ").strip()

    for emp in employees:
        if emp[0] == emp_id:
            print("Employee Record Found!")
            print("Employee ID:", emp[0])
            print("Employee Name:", emp[1])
            return

    print("Employee record not found!")


# Function to UPDATE an employee record
def update():
    emp_id = input("Enter Employee ID to update: ").strip()

    for i in range(len(employees)):
        if employees[i][0] == emp_id:
            new_name = input("Enter New Employee Name: ").strip()

            if not new_name:
                print("Employee Name cannot be empty!")
                return

            employees[i] = (emp_id, new_name)
            print("Employee record updated successfully!")
            return

    print("Employee record not found!")


# Function to CLEAR the entire stack
def clear():
    if not employees:
        print("Stack is already Empty!")
        return

    confirm = input("Are you sure you want to clear the stack (y/n)? ")

    if confirm.lower().strip() == "y":
        employees.clear()
        print("All employee records deleted!")
    else:
        print("Operation cancelled.")


# Main program
while True:

    print("\n========== EMPLOYEE STACK MENU ==========")
    print("1. PUSH       - Add Employee")
    print("2. POP        - Delete Employee")
    print("3. DISPLAY    - Display All Employees")
    print("4. PEEK       - View Top Employee")
    print("5. SEARCH     - Search Employee")
    print("6. UPDATE     - Update Employee Name")
    print("7. COUNT      - Count Employee Records")
    print("8. CLEAR      - Delete All Records")
    print("9. EXIT       - Exit Program")
    print("=========================================")

    try:
        choice = int(input("Enter your choice (1-9): "))

        if choice == 1:
            push()

        elif choice == 2:
            pop()

        elif choice == 3:
            display()

        elif choice == 4:
            peek()

        elif choice == 5:
            search()

        elif choice == 6:
            update()

        elif choice == 7:
            count()

        elif choice == 8:
            clear()

        elif choice == 9:
            print("Thank you! Program terminated.")
            break

        else:
            print("Invalid choice! Enter a number from 1 to 9.")

    except ValueError:
        print("Invalid input! Please enter a valid number.")