import re

def main():
    print(convert(input("Hours: ")))


def convert(s):

    matches = re.search(r"^(?P<from_h>\d{1,2})(?:\:(?P<from_m>\d{1,2}))? (?P<from_tod>AM|PM) (?:to) "
                            r"(?P<to_h>\d{1,2})(?:\:(?P<to_m>\d{1,2}))? (?P<to_tod>AM|PM)$", s)

    if not matches:
        raise ValueError("Invalid input value")

    from_h = int(matches.group("from_h"))
    from_m = matches.group("from_m")
    from_m = int(from_m) if from_m else 0
    from_tod = matches.group("from_tod")

    to_h = int(matches.group("to_h"))
    to_m = matches.group("to_m")
    to_m = int(to_m) if to_m else 0
    to_tod = matches.group("to_tod")

    start = convert_time(from_h, from_m, from_tod)
    end = convert_time(to_h, to_m, to_tod)

    return f"{start} to {end}"

def convert_time(hour, min, tod):
    if hour < 1 or hour > 12:
        raise ValueError("Invalid input")
    if min < 0 or min > 59:
        raise ValueError

    if tod == "AM":
        if hour == 12:
            hour = 0
    else:
        if hour != 12:
            hour += 12

    return f"{hour:02}:{min:02}"

if __name__ == "__main__":
    main()
