Stack = []


def Push():
    """Add an ENT doctor's complete details to the top of the stack."""
    doc_id = int(input("Enter the Doctor ID: "))
    doc_name = input("Enter the Name of the Doctor: ")
    mobile = input("Enter the Mobile Number of the Doctor: ").strip()
    specialisation = input("Enter the Specialisation: ")

    if specialisation.strip().upper() == "ENT":
        Stack.append([doc_id, doc_name, mobile, specialisation])
        print("Doctor details added successfully.")
    else:
        print("Only ENT specialists can be added.")


def Pop():
    """Remove and display the top doctor record, if one exists."""
    if not Stack:
        print("Stack is empty")
    else:
        print("The deleted doctor detail is:", Stack.pop())


def Peek():
    """Display the top doctor record without removing it."""
    if not Stack:
        print("Stack is empty")
    else:
        print("The top of the stack is:", Stack[-1])


def Disp():
    """Display all doctor records from top to bottom."""
    if not Stack:
        print("Stack is empty")
    else:
        print("Doctor details in the stack:")
        for doctor in reversed(Stack):
            print(doctor)


def main():
    """Main function to run the stack operations."""
    while True:
        print("\nMenu:")
        print("1. Push")
        print("2. Pop")
        print("3. Peek")
        print("4. Display")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            Push()
        elif choice == '2':
            Pop()
        elif choice == '3':
            Peek()
        elif choice == '4':
            Disp()
        elif choice == '5':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

main()