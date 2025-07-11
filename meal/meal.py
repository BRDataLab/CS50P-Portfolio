def main():
    time = input("Enter a time ").strip()
    hours, minutes = time.split(":")
    returnedvalue = convert(hours, minutes)
    
    if returnedvalue >= 7.00 and returnedvalue <= 8.00:
            print("breakfast time")
    elif returnedvalue >= 12.00 and returnedvalue <= 13.00:
            print("lunch time")
    elif returnedvalue >= 18.00 and returnedvalue <= 19.00:
            print("dinner time")
    else:
            print("")


def convert(h, m):
    hours = int(h)
    minutes = round(float(m)/60,2)
    totaltime = hours + minutes
   # print(totaltime)
    return (totaltime)

if __name__ == "__main__":
    main()

