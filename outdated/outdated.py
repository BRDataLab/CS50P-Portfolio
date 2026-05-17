while True:
    try:
        user_input = input("Date: ")
        if ',' in user_input:
            user_input = user_input.replace(',', '')
        month, day, year = user_input.split(" ")
        year = int(year)
        date = int(date)

        if date > 31 or date < 1:
            continue

        elif '/' in user_input:
            month, date, year = user_input.split("/")
            year = int(year)
            date = int(date)

            if month > date:
                continue
            else:
                print(f"{int(year)}-{month}-{date:02}")
        else:
            continue
    except ValueError:
        print("Enter correct date format")
        continue
    except EOFError:
        print("Exiting program")
        break


