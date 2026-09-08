print("Enter numbers. Type 'done' to finish.")

with open("numeric_data.txt", "w") as file:
    while True:
        num = input("Enter a number (Enter 'done' to stop input): ").strip()

        if num.lower() == "done":
            break

        try:
            float(num)
            file.write(num + "\n")
        except ValueError:
            print("Invalid number.")

print("\nData saved to numeric_data.txt.")
