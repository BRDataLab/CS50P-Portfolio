import re



def main():
    print(count(input("Text: ")))


def count(s):

    s = s.lower().strip()

    count = 0
    match = re.findall(r"\bum\b", s,re.IGNORECASE )
    #print(match)
    return len(match)


if __name__ == "__main__":
    main()
