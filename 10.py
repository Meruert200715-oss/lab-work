with open("records.json", "w", encoding="utf-8") as file:
    json.dump(loan_records, file, indent=4)

with open("records.json", "r", encoding="utf-8") as file:
    restored_records = json.load(file)

print("Restored records:")
for record in restored_records:
    print(record)

print("\nNumber of restored records:", len(restored_records))

total_value = sum(record["value"] for record in restored_records)
print("Total of numeric values:", total_value)
