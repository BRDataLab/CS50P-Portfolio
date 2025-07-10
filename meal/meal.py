time = input("Enter a time")# ##.## format 7:30
hours, minutes = (time.split(":"))

def convert(hours, minutes):
    hours = int(hours)
    minutes = (minutes/60).float()
    print (hours + minutes)
    return hours + minutes


convert(hours, minutes)
