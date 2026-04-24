try:
    # Open 'score.txt' in read mode ('r')
    with open("score.txt", "r") as file:
        saved_score = file.read()
    print(f"The saved score is: {saved_score}")
except FileNotFoundError:
    print("The file score.txt does not exist yet.")
