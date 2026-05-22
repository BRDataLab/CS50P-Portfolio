import random
import sys
while True:
    try:
        level = int(input("Level: "))#10
    except ValueError:
        continue
    if level >= 0:
        random_num = random.randint(1, level)#510
        while True:
            try:
                guess = int(input("Guess: "))#1
            except ValueError:
                continue
            if guess >= 0:
                if guess > random_num:
                    print("Too large!")
                    continue
                elif guess < random_num:
                    print("Too small!")
                    continue
                elif guess == random_num:
                    print("Just right!")
                    sys.exit()

            else:
                continue
    else:
        continue






