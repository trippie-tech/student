import random

number = random.randint(1, 10)
attempts = 0

while True:
    guess = int(input("Guess number(1-10): "))
    attempts += 1
    if guess == number:
        print("Correct attempt:", attempts)
        break
    else:
        print("Try again!")
