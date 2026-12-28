filename = "username.json"

try:
    with open(filename, "r", encoding="utf-8") as file:
        username = json.load(file)
except FileNotFoundError:
    username = ""
    while not username:
        username = input("Enter your username: ").strip()
    with open(filename, "w", encoding="utf-8") as file:
        json.dump( username, file)
    print(f"Welcome {username}!Your peofile has been added to the database.")
else:
    print(f"welcome back {username}!")