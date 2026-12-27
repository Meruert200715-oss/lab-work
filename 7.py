while True:
    value = input("Enter value (or q to cancel): ")

    if value.lower() == "q":
        print("Operation cancelled.")
        break

    try:
        value = float(value)

        if value < 0:
            print("Value cannot be negative.")
            continue

        break

    except ValueError:
        print("Invalid input. Please enter a number.")

if value != "q":
    name = input("Enter name: ")
    category = input("Enter category: ")
    status = input("Enter status: ")
    code = input("Enter code: ")

    new_record = f"{name};{category};{status};{value};{code}"

    with open("records.txt", "a", encoding="utf-8") as file:
        file.write(new_record + "\n")