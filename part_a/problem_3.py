def save_score(score):
    with open("score.txt", "w") as file:
        file.write(str(score))
    print("Score saved via function.")

def load_score():
    try:
        with open("score.txt", "r") as file:
            return file.read()
    except FileNotFoundError:
        return "File not found."

if __name__ == "__main__":
    # Testing the functions
    save_score(95)
    print("Loaded Score:", load_score())
