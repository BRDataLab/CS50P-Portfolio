def main():
    time = input("Enter a time ").strip()
    returnedvalue = convert(time)

    if returnedvalue >= 7.00 and returnedvalue <= 8.00:
            print("breakfast time")
    elif returnedvalue >= 12.00 and returnedvalue <= 13.00:
            print("lunch time")
    elif returnedvalue >= 18.00 and returnedvalue <= 19.00:
            print("dinner time")
    else:
            print("")


def convert(time):
    hours, minutes = time.split(":")
    h = int(hours)
    m = round(float(minutes)/60,2)
    totaltime = h + m
    #print(totaltime)
    return (totaltime)

if __name__ == "__main__":
    main()

