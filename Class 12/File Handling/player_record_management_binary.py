import pickle

# (a) Function to input player data and append it to a binary file
def Add_Player():
    n = int(input("Enter number of players: "))

    with open("Player.dat", "ab") as f:
        for i in range(n):
            player_id = int(input("Enter Player ID: "))
            name = input("Enter Player Name: ")
            sport = input("Enter Sport: ")
            fee = float(input("Enter Fee: "))
            training_years = int(input("Enter Training Years: "))

            record = [player_id, name, sport, fee, training_years]
            pickle.dump(record, f)

    print("Player records added successfully!")


# (b) Function to increase fee by 10% for Tennis players
def Update_Fee():
    records = []

    try:
        with open("Player.dat", "rb") as f:
            while True:
                record = pickle.load(f)

                if record[2].lower() == "tennis":
                    record[3] *= 1.10

                records.append(record)

    except EOFError:
        pass

    with open("Player.dat", "wb") as f:
        for record in records:
            pickle.dump(record, f)

    print("Tennis players' fees updated successfully!")


# (c) Function to display all player records
def Display():
    try:
        with open("Player.dat", "rb") as f:
            while True:
                record = pickle.load(f)
                print(record)

    except EOFError:
        pass

    except FileNotFoundError:
        print("Player file does not exist.")


# Main program
Add_Player()
Update_Fee()
Display()