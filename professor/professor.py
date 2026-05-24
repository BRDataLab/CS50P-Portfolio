import random

def main():
    level= get_level()

    question_count = 0
    score = 0
    while question_count < 10:
        x = generate_integer(level)
        y = generate_integer(level)
        right_answer =(x+y)

        error_count= 0
        while error_count < 3:
            try:
                answer = int(input(f"{x} + {y} = "))
            except ValueError:
                error_count+=1
                print("EEE")
                continue
            if answer == right_answer:
                question_count+=1
                score+=1
                break

            else:
                error_count+=1
                print("EEE")
                if error_count == 3:
                    print(f"{x} + {y} = {right_answer} ")
                    question_count+=1

    print(f"Score: {score} ")

def get_level():
    while True:
        try:
            level = int(input("Level: "))
        except ValueError:
            continue
        if level not in [1,2,3]:
            continue
        else:
             return level

def generate_integer(level):
    if level == 1:
        return (random.randrange(0,10))
    elif level == 2:
        return (random.randrange(10,100))
    else:
        return (random.randrange(100,1000))

if __name__ == "__main__":
    main()
