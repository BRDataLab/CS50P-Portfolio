import re

def main():
    print(validate(input("IPv4 Address: ")))

def validate(ip):

    matches = re.search(r"^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$",ip)
    #print(matches)
    if not matches:
        return False
    for group in matches.groups():
        if not 0 <= int(group) <= 255:
            return False

        if len(group) > 1 and group[0] == "0":
            return False

    return True

if __name__ == "__main__":
    main()
