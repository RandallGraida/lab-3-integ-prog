def save_result(subject, score):
    with open("exam_result.txt", "w") as file:
        # Saving both separated by a comma
        file.write(f"{subject},{score}")
    print("Exam result saved.")

def load_result():
    try:
        with open("exam_result.txt", "r") as file:
            data = file.read().split(',') # Split the string back into a list
            if len(data) == 2:
                print(f"Subject: {data[0]}, Score: {data[1]}")
            else:
                print("Data format is incorrect.")
    except FileNotFoundError:
        print("File not found.")

if __name__ == "__main__":
    # Testing the functions
    save_result("Computer Science", 98)
    load_result()
