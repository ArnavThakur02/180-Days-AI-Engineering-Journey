import random

target = random.randint(1, 100)
attempts = 0

while True:
    guess = int(input("Enter a number:"))
    attempts += 1

    if guess > target:
        print("Too High!")
    elif guess < target:
        print("Too Low!")
    else:
        print("Correct Guess!")
        print("Total attempts:", attempts)
        break