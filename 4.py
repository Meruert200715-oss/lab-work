query = input("Enter search term: ").strip()

if not query:
    print("Search term cannot be empty.")
else:
    query_lower = query.lower()
    matches = []

    with open("records.txt", "r", encoding="utf-8") as file:
        for line in file:
            clean_line = line.strip()
            if not clean_line:
                continue
            if query_lower in clean_line.lower():
                matches.append(clean_line)

    if matches:
        for record in matches:
            print(record)
    else:
        print("No matching records")