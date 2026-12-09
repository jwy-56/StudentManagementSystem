
import json
import os

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

DATA_FILE = os.path.join(DATA_DIR, "students.json")

# Save
def save_students(students):
    with open(DATA_FILE, "w") as file:
        json.dump(students, file, indent=4)


# Load
def load_students():
    try:
        with open(DATA_FILE, "r") as file:
            students = json.load(file)
            return students

    except FileNotFoundError:
        print("No saved data found. Using default students.")
        return None