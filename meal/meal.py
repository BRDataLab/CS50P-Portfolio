def main():
    time = input("Enter a time").strip()# ##.## format 7:30
    hours, minutes = time.split(":")
    result = convert(hours, minutes)
    

def convert(h, m):
    hours = int(h)
    minutes = round(float(m)/60,2)
    totaltime = hours + minutes
    return (totaltime)


main()

