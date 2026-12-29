import json

try:
    with open("username.json", encoding="utf-8") as file:
        username = json.load(file)
except FileNotFoundError:
    username = ""
    while not username:
        username = input("What is your name? ").strip()
    with open("username.json", "w", encoding="utf-8") as file:
        json.dump(username, file)
    print(f"Saved. Nice to meet you, {username}.")
else:
    print(f"Welcome back, {username}! Ready to check the league goals?")
