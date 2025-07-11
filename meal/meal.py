def main():
    time = input("Enter a time").strip()# ##.## format 7:30
    hours, minutes = time.split(":")
    totaltime = convert(hours, minutes)
if totaltime 7.00 >= 8.00:
        print("breakfast time")
elif totaltime >= 12.00 and totaltime <= 13.00:
        print("lunch time")
elif totaltime >= 18.00 and totaltime <= 19.00:
        print("dinner time")
else:
        print("")


def convert(h, m):
    hours = int(h)
    minutes = round(float(m)/60,2)
    totaltime = hours + minutes
    return (totaltime)


main()

