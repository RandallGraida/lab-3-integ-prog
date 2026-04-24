def save_name(name):
    with open("student_name.txt", "w") as file:
        file.write(name)
    print("Student name saved.")

def load_name():
    try:
        with open("student_name.txt", "r") as file:
            return file.read()
    except FileNotFoundError:
        return "File not found."

if __name__ == "__main__":
    # 1. Save a name
    save_name("John Doe")

    # 2. Display the loaded name
    loaded = load_name()
    print(f"The loaded name is: {loaded}")
