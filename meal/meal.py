def main():
    time = input("Enter a time")# ##.## format 7:30
    hours, minutes = (time.split(":"))
    result = convert(hours, minutes)
    print(f"Total time in hours: {result}")


def convert(hours, minutes):
    hours = int(hours)
    minutes = (minutes/60).float()
    totaltime = hours + minutes
    print (totaltime)
    return (totaltime)


main()

