import json


def average(total, count):
    """Return total / count, or None when count is zero."""
    try:
        result = total / count
    except ZeroDivisionError:
        print("Cannot calculate an average with zero records")
        return None
    else:
        return result


def show_file_summary(filename):
    """Print the number of nonempty lines and words in a text file."""
    try:
        with open(filename, encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print(f"File not found: {filename}")
    else:
        lines = [line for line in text.splitlines() if line.strip()]
        print(f"{filename}: {len(lines)} lines, about {len(text.split())} words")


print("=== Task 1: All league seasons ===")
with open("records.txt", encoding="utf-8") as file:
    print(file.read().rstrip())

print("\n=== Task 2: Line by line ===")
with open("records.txt", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(f"{number}. {line.rstrip()}")

print("\n=== Task 3: List of records ===")
with open("records.txt", encoding="utf-8") as file:
    lines = file.readlines()

records = []
for line in lines:
    line = line.strip()
    if line:
        name, category, status, value, code = line.split(";")
        records.append({"name": name, "category": category, "status": status, "value": int(value), "code": code})
print(records)

print("\n=== Task 4: Search ===")
for attempt in range(3):
    term = input("Search (player or league): ").strip().lower()
    if not term:
        print("Search term cannot be empty")
        continue
    matches = [line.strip() for line in lines if term in line.lower()]
    if matches:
        for match in matches:
            print(match)
    else:
        print("No matching records")

print("\n=== Task 5: Summary file ===")
values = [record["value"] for record in records]
with open("summary.txt", "w", encoding="utf-8") as file:
    file.write("Topic: Sports, league goals per player season\n")
    file.write(f"Number of records: {len(records)}\n")
    file.write(f"Total: {sum(values)} goals\n")
    file.write(f"Smallest: {min(values)} goals\n")
    file.write(f"Largest: {max(values)} goals\n")
with open("summary.txt", encoding="utf-8") as file:
    print(file.read().rstrip())

print("\n=== Task 6 and 7: Add a season ===")
name = input("Player: ").strip()
category = input("League: ").strip()
status = input("Status (champion / no title): ").strip()
while True:
    answer = input("Goals (q to cancel): ").strip()
    if answer.lower() == "q":
        value = None
        break
    try:
        value = int(answer)
    except ValueError:
        print("Please enter a whole number, like 12")
        continue
    if value < 0:
        print("Goals cannot be negative")
        continue
    break

if value is None:
    print("Cancelled, nothing was added")
else:
    code = input("Season code: ").strip()
    with open("records.txt", encoding="utf-8") as file:
        text = file.read()
    with open("records.txt", "a", encoding="utf-8") as file:
        if text and not text.endswith("\n"):
            file.write("\n")
        file.write(f"{name};{category};{status};{value};{code}\n")
with open("records.txt", encoding="utf-8") as file:
    print(file.read().rstrip())

print("\n=== Task 8: Average ===")
for total, count in [(sum(values), len(values)), (0, 0)]:
    print(f"average({total}, {count}) -> {average(total, count)}")

print("\n=== Task 9: Several files ===")
for filename in ["records.txt", "missing.txt", "players.txt"]:
    show_file_summary(filename)

print("\n=== Task 10: JSON ===")
with open("records.json", "w", encoding="utf-8") as file:
    json.dump(records, file, indent=2)
with open("records.json", encoding="utf-8") as file:
    restored = json.load(file)
for record in restored:
    print(record)
print(f"Restored records: {len(restored)}")
print(f"Total goals: {sum(record['value'] for record in restored)}")
