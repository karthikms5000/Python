print("Enter numbers. Type 'done' to finish.")

try:
    with open("numeric_data.txt", "w") as file:
        while True:
            try:
                value = input("Enter a number (Enter 'done' to stop input): ").strip()

                if value.lower() == "done":
                    break

                num = float(value)

                file.write(str(num) + "\n")

            except ValueError:
                print("Invalid number.")
            except EOFError:
                print("\nInput ended.")
                break

    print("\nData saved to numeric_data.txt.")

except OSError as e:
    print("Could not save the file: ", e)
except KeyboardInterrupt:
    print("\nInput interrupted.")