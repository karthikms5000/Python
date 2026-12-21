def count_digits():
    count = 0
    try:
        with open("Space.txt","r") as file:
            for line in file:
                for char in line:
                    if char.isdigit():
                        count = count + 1
    except FileNotFoundError:
        print("File not found!")
    return count

total = count_digits()
print("Total digits:", total)
