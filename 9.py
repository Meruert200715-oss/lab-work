def show_file_summary(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
    except FileNotFoundError:
        print(f"File not found: {filename}")
    else:
        lines = content.splitlines()
        
        nonempty_lines = 0
        for line in lines:
            if line.strip():
                nonempty_lines += 1

        word_count = len(content.split())

        print(f"{filename} -> Nonempty lines: {nonempty_lines}, Word count: {word_count}")


with open("extra_notes.txt", "w", encoding="utf-8") as file:
    file.write("Library rules: return books within 14 days.\n\nOverdue fee applies after due date.\n")

for name in ["records.txt", "extra_notes.txt", "missing_loans.txt"]:
    show_file_summary(name)
