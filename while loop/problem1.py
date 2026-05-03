# Guessing games

import random
jackpot = random.randint(1,100)

guess =int(input("Guess kro!"))
counter = 1

while guess != jackpot:

    if guess < jackpot:
        print("guess higher")
    else:
        print("guess lower")

    guess =int(input("Guess kro!"))
    counter += 1

else:
    print("correct guess")
    print("attempts",counter)


