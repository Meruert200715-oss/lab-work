with open("record.txt.py", "r", encoding="utf-8") as file:
    lines = file.readlines()

records = []

for line in lines:
    line = line.strip()
    if not line:
        continue

    name, category, status, value, code = line.split(";")

    record = {
        "name": name,
        "category": category,
        "status": status,
        "value": int(value),
        "code": code
    }
    records.append(record)

print(records)