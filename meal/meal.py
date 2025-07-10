def main():
    time = input("Enter a time").strip()# ##.## format 7:30
    hours, minutes = float(time.split(":"))
    result = convert(hours, minutes)
    print(f"Total time in hours: {result}")


def convert(h, m):
    hours = int(h)
    minutes = (m/60)
    totaltime = hours + minutes
    return (totaltime)


main()

