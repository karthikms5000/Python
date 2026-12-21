import pickle

def countrec():
    count = 0

    try:
        with open("STUDENT.DAT", "rb") as f:
            while True:
                try:
                    rec = pickle.load(f)

                    if rec[2] > 75:
                        print(rec)
                        count += 1

                except EOFError:
                    break

        print("Number of students scoring above 75%:", count)

    except FileNotFoundError:
        print("STUDENT.DAT not found.")


countrec()