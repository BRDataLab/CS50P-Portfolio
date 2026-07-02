def main():
    while True:
        fraction = input("Fraction: ")
        percentage = convert(fraction)
        print (gauge(percentage))


def convert(fraction):

    x,y = fraction.split("/")
    x = int(x)
    y = int(y)

    if x > y:
        raise ValueError
    if not isinstance(x, int):
        raise ValueError
    if not isinstance(y, int):
        raise ValueError
    if y==0:
        raise ZeroDivisionError

    else:
        return round(x/y*100)

def gauge(percentage):
    if percentage <= 1:
        return("E")
    elif percentage >= 99:
        return("F")
    else:
        return (f'{percentage}%')


if __name__ == "__main__":
    main()
