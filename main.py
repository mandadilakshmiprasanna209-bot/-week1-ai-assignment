import json
import random
from datetime import datetime

# Read data from JSON file
with open("tips.json", "r") as file:
    data = json.load(file)

# Ask user name
name = input("Enter your name: ")

# Personalized greeting
print(f"\nHello {name}! Welcome to Smart Student Assistant.")

while True:
    print("\n===== MENU =====")
    print("1. Generate Study Tip")
    print("2. Generate Motivation Quote")
    print("3. Display Current Date & Time")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        result = random.choice(data["tips"])
        print("\nStudy Tip:")
        print(result)

    elif choice == "2":
        result = random.choice(data["quotes"])
        print("\nMotivation Quote:")
        print(result)

    elif choice == "3":
        result = str(datetime.now())
        print("\nCurrent Date & Time:")
        print(result)

    elif choice == "4":
        print("Thank you for using Smart Student Assistant!")
        break

    else:
        result = "Invalid Choice"
        print(result)

    # Save result to output file
    with open("output.txt", "a") as file:
        file.write(result + "\n")