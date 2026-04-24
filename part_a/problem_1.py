score = input("Enter the score: ")

# Open 'score.txt' in write mode ('w')
with open("score.txt", "w") as file:
    file.write(score)

print("Score successfully saved to score.txt")
