name = input("Enter name: ")
category = input("Enter category: ")
status = input("Enter status: ")
value = input("Enter value: ")
code = input("Enter code: ")

new_record = f"{name};{category};{status};{value};{code}"

with open("records.txt", "r", encoding="utf-8") as file:
    content = file.read()

separator = ""
if content and not content.endswith("\n"):
    separator = "\n"

with open("records.txt", "a", encoding="utf-8") as file:
    file.write(separator + new_record + "\n")

print("\nUpdated records:")
with open("records.txt", "r", encoding="utf-8") as file:
    print(file.read())
