with open("records.txt", "r", encoding="utf-8") as file:
    content = file.read()

    content = content.rstrip()

    print("Library Loan Records:")
    print(content)