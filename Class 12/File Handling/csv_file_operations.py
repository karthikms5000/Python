# csv_manager.py
# A simple menu-driven program to manage records in a CSV file.
# Written for Python 3.14.8 (uses only the csv and pathlib modules).

import csv
from pathlib import Path

# The CSV file lives in the same folder where you run the program.
CSV_FILE = Path("students.csv")

# The header row. It is written first every time the file is saved.
HEADER = ["ID", "Name", "Age", "Course"]


# ---------------------------------------------------------------
# Input helper functions (validation)
# ---------------------------------------------------------------

def get_text(prompt):
    """Keep asking until the user types something (not empty)."""
    while True:
        text = input(prompt).strip()
        if text == "":
            print("Input cannot be empty. Please try again.")
        else:
            return text


def get_id(prompt):
    """Keep asking until the user types a number for the ID."""
    while True:
        text = input(prompt).strip()
        if text == "":
            print("Input cannot be empty. Please try again.")
        elif not text.isdecimal():  # True only if every character is a digit
            print("ID must contain digits only (for example: 101).")
        else:
            return str(int(text))  # "007" becomes "7"


def is_valid_age(text):
    """Return True if text is a number from 1 to 120."""
    if not text.isdecimal():
        return False
    age = int(text)
    if age < 1 or age > 120:
        return False
    return True


def get_age(prompt):
    """Keep asking until the user types a valid age."""
    while True:
        text = input(prompt).strip()
        if text == "":
            print("Input cannot be empty. Please try again.")
        elif is_valid_age(text):
            return str(int(text))
        else:
            print("Age must be a number between 1 and 120.")


def get_text_or_keep(prompt, old_value):
    """Used when modifying. Pressing Enter keeps the old value."""
    text = input(prompt).strip()
    if text == "":
        return old_value
    return text


def get_age_or_keep(prompt, old_value):
    """Used when modifying. Pressing Enter keeps the old age."""
    while True:
        text = input(prompt).strip()
        if text == "":
            return old_value
        if is_valid_age(text):
            return str(int(text))
        print("Age must be a number between 1 and 120.")


def ask_yes_no(prompt):
    """Return True for yes and False for no."""
    while True:
        answer = input(prompt).strip().lower()
        if answer == "y" or answer == "yes":
            return True
        if answer == "n" or answer == "no":
            return False
        print("Please type y or n.")


# ---------------------------------------------------------------
# File helper functions
# ---------------------------------------------------------------

def file_is_ready():
    """Check that the CSV file exists. Print a message if it does not."""
    if CSV_FILE.exists():
        return True
    print("The file '" + CSV_FILE.name + "' does not exist.")
    print("Please choose option 1 to create it first.")
    return False


def read_records():
    """Read the CSV file with csv.reader. Return the records WITHOUT the header."""
    records = []
    with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        is_header_row = True
        for row in reader:
            if is_header_row:
                is_header_row = False  # skip the header row
            elif len(row) == 4:  # ignore blank or damaged lines
                records.append(row)
    return records


def write_all_records(records):
    """Rewrite the whole file: header first, then all the records."""
    with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(HEADER)      # one row: the header
        writer.writerows(records)    # many rows: all the records


def find_index(records, record_id):
    """Return the position of the record with this ID, or -1 if not found."""
    index = 0
    for record in records:
        if record[0] == record_id:
            return index
        index = index + 1
    return -1


def get_new_record(saved_records, new_rows):
    """Ask the user for one record. The ID must not be used already."""
    while True:
        record_id = get_id("Enter ID (numbers only): ")
        if find_index(saved_records, record_id) != -1:
            print("That ID already exists in the file. Use a different ID.")
        elif find_index(new_rows, record_id) != -1:
            print("You already entered that ID just now. Use a different ID.")
        else:
            break
    name = get_text("Enter Name: ")
    age = get_age("Enter Age: ")
    course = get_text("Enter Course: ")
    return [record_id, name, age, course]


# ---------------------------------------------------------------
# Display helper functions
# ---------------------------------------------------------------

def make_cell(text, width):
    """Cut long text and pad short text so columns line up."""
    if len(text) > width - 1:
        text = text[:width - 1]
    return text.ljust(width)


def print_table(records):
    """Print records as a neat table."""
    line = "-" * 56
    print(line)
    print(make_cell("ID", 6) + make_cell("Name", 22) + make_cell("Age", 6) + make_cell("Course", 22))
    print(line)
    for record in records:
        print(make_cell(record[0], 6) + make_cell(record[1], 22) + make_cell(record[2], 6) + make_cell(record[3], 22))
    print(line)


# ---------------------------------------------------------------
# The seven operations
# ---------------------------------------------------------------

def create_file():
    """1. Create a new CSV file and add records."""
    print("--- Create CSV File ---")
    if CSV_FILE.exists():
        print("The file '" + CSV_FILE.name + "' already exists.")
        if not ask_yes_no("Overwrite it? All old records will be lost (y/n): "):
            print("Cancelled. The old file was not changed.")
            return

    new_rows = []
    while True:
        row = get_new_record([], new_rows)
        new_rows.append(row)
        if not ask_yes_no("Add another record? (y/n): "):
            break

    write_all_records(new_rows)
    print("File created with " + str(len(new_rows)) + " record(s).")


def add_record():
    """2. Add ONE new record to an existing CSV file."""
    print("--- Add Record ---")
    if not file_is_ready():
        return

    records = read_records()
    row = get_new_record(records, [])

    # "a" means append: the new row goes at the end of the file.
    with CSV_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(row)
    print("Record added.")


def search_record():
    """3. Search for records by ID, Name or Course."""
    print("--- Search Record ---")
    if not file_is_ready():
        return

    records = read_records()
    if len(records) == 0:
        print("The file has no records yet.")
        return

    print("Search by:")
    print("  1. ID")
    print("  2. Name")
    print("  3. Course")
    choice = input("Enter your choice (1-3): ").strip()

    if choice == "1":
        column = 0
    elif choice == "2":
        column = 1
    elif choice == "3":
        column = 3
    else:
        print("Invalid choice.")
        return

    if column == 0:
        keyword = get_id("Enter the ID to search for: ")
    else:
        keyword = get_text("Enter the text to search for: ").lower()

    found = []
    for record in records:
        if column == 0:
            if record[0] == keyword:       # ID must match exactly
                found.append(record)
        else:
            if keyword in record[column].lower():   # part of the text is enough
                found.append(record)

    if len(found) == 0:
        print("No matching records found.")
    else:
        print("Found " + str(len(found)) + " matching record(s):")
        print_table(found)


def modify_record():
    """4. Modify an existing record (the ID cannot be changed)."""
    print("--- Modify Record ---")
    if not file_is_ready():
        return

    records = read_records()
    record_id = get_id("Enter the ID of the record to modify: ")
    index = find_index(records, record_id)
    if index == -1:
        print("No record with ID " + record_id + " was found.")
        return

    record = records[index]
    print("Current record:")
    print_table([record])

    print("Press Enter to keep the current value.")
    record[1] = get_text_or_keep("New Name [" + record[1] + "]: ", record[1])
    record[2] = get_age_or_keep("New Age [" + record[2] + "]: ", record[2])
    record[3] = get_text_or_keep("New Course [" + record[3] + "]: ", record[3])

    records[index] = record
    write_all_records(records)
    print("Record updated.")


def append_records():
    """5. Append SEVERAL more records at the end of the file."""
    print("--- Append Records ---")
    if not file_is_ready():
        return

    records = read_records()
    new_rows = []
    while True:
        row = get_new_record(records, new_rows)
        new_rows.append(row)
        if not ask_yes_no("Add another record? (y/n): "):
            break

    with CSV_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(new_rows)   # write all new rows at once
    print(str(len(new_rows)) + " record(s) appended.")


def delete_record():
    """6. Delete a record."""
    print("--- Delete Record ---")
    if not file_is_ready():
        return

    records = read_records()
    record_id = get_id("Enter the ID of the record to delete: ")
    index = find_index(records, record_id)
    if index == -1:
        print("No record with ID " + record_id + " was found.")
        return

    print("Record to delete:")
    print_table([records[index]])
    if ask_yes_no("Are you sure you want to delete it? (y/n): "):
        records.pop(index)
        write_all_records(records)
        print("Record deleted.")
    else:
        print("Cancelled. Nothing was deleted.")


def display_records():
    """7. Display all records in a table."""
    print("--- All Records ---")
    if not file_is_ready():
        return

    records = read_records()
    if len(records) == 0:
        print("The file has no records yet.")
    else:
        print_table(records)
        print("Total records: " + str(len(records)))


# ---------------------------------------------------------------
# Main menu
# ---------------------------------------------------------------

def show_menu():
    print()
    print("===== CSV Record Manager =====")
    print("1. Create CSV file")
    print("2. Add record")
    print("3. Search record")
    print("4. Modify record")
    print("5. Append records")
    print("6. Delete record")
    print("7. Display all records")
    print("8. Exit")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-8): ").strip()
        print()

        if choice == "1":
            create_file()
        elif choice == "2":
            add_record()
        elif choice == "3":
            search_record()
        elif choice == "4":
            modify_record()
        elif choice == "5":
            append_records()
        elif choice == "6":
            delete_record()
        elif choice == "7":
            display_records()
        elif choice == "8":
            print("Goodbye!")
            break
        elif choice == "":
            print("Please enter a number from 1 to 8.")
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


main()
