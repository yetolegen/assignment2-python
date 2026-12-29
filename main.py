import json

FILENAME = "records.json"


def load_records():
    """Return the saved records, or an empty list if the file is missing."""
    try:
        with open(FILENAME, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_records(records):
    """Save the records to the JSON file."""
    with open(FILENAME, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=2)


def ask_goals():
    """Return a number of goals that is zero or more, or None if cancelled."""
    while True:
        answer = input("Goals (q to cancel): ").strip()
        if answer.lower() == "q":
            return None
        try:
            goals = int(answer)
        except ValueError:
            print("Please enter a whole number, like 12")
            continue
        if goals < 0:
            print("Goals cannot be negative")
            continue
        return goals


def collect_record():
    """Ask for a new season and return it, or None if cancelled."""
    name = input("Player (q to cancel): ").strip()
    if name.lower() == "q":
        return None
    category = input("League: ").strip()
    status = input("Status (champion / no title): ").strip()
    goals = ask_goals()
    if goals is None:
        return None
    code = input("Season code: ").strip()
    return {"name": name, "category": category, "status": status, "value": goals, "code": code}


def calculate_summary(records):
    """Return count, total, average, minimum and maximum goals, or None for no records."""
    if not records:
        return None
    values = [record["value"] for record in records]
    return {
        "count": len(values),
        "total": sum(values),
        "average": sum(values) / len(values),
        "minimum": min(values),
        "maximum": max(values),
    }


def show_summary(summary):
    """Print the summary."""
    if summary is None:
        print("No records available")
        return
    print(f"Seasons: {summary['count']}")
    print(f"Total: {summary['total']} goals")
    print(f"Average: {summary['average']:.2f} goals")
    print(f"Minimum: {summary['minimum']} goals")
    print(f"Maximum: {summary['maximum']} goals")


def main():
    """Load records, let the user add one, save it and show the summary."""
    records = load_records()
    print(f"Loaded records: {len(records)}")
    record = collect_record()
    if record is None:
        print("Cancelled, nothing was added")
    else:
        records.append(record)
        save_records(records)
        print("Saved")
    show_summary(calculate_summary(records))


if __name__ == "__main__":
    main()
