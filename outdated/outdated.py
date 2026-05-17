months = {"January":1,"February":2,"March":3,"April":4,"May":5,"June":6,"July":7,"August":8,"September":9,
         "October":10,"November":11,"December":12}
while True:
    try:
        user_input = input("Date: ")
        if ',' in user_input: # check for , in the input
            user_input = user_input.replace(',', '')
            month, date, year = user_input.split(" ")
            if month not in months:
                continue
            month = months[month]
            year = int(year)
            month = int(month)
            date = int(date)
            if date > 31 or date < 1 or month > 12 or month < 1:
                continue
            else:
                print(f"{year}-{month:02}-{date:02}")
                break

        elif '/' in user_input:                            # check for , in the input
            month, date, year = user_input.split("/")
            year = int(year)
            month = int(month)
            date = int(date)

            if date > 31 or date < 1 or month > 12 or month < 1:
                continue
            else:
                print(f"{year}-{month:02}-{date:02}")
                break
        else:           # any other incorrect format
            continue
    except ValueError:
        print("Enter correct date format")
        continue
    except EOFError:
        print("Exiting program")
        break


