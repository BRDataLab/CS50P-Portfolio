from datetime import date
import inflect
import sys

p = inflect.engine()

def main():

    try:
        dob = input("Date of Birth: ")#convert from str to date format
        dob =  date.fromisoformat(dob)
    except ValueError:
            sys.exit(1)

    today = date.today()

    age_minutes = calculate_minutes(dob, today)

    words = p.number_to_words(age_minutes, andword="")
    words = words.capitalize()

    print(words,"minutes")

def calculate_minutes(dob, today):
    difference = today - dob
    age_minutes = difference.days * 24 * 60
    return age_minutes


if __name__ == "__main__":
    main()



