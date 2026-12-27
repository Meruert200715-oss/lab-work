values = []
for record in loan_records:
    values.append(record["value"])

total_values = len(values)
sum_values = sum(values)
min_values = min(values)
max_values = max(values)

report = (
    "Topic: Library book loans\n"
    "Unit: days\n"
    f"Records: {total_values}\n"
    f"Total: {sum_values}\n"
    f"Minimum: {min_values}\n"
    f"Maximum: {max_values}\n"
)

with open("summary.txt", "w", encoding="utf-8") as file:
    file.write(report)
