def main():
    mood = input("Enter a string with smileys: ")
    emoji=convert(mood)
    print(emoji)


def convert(x):

    x = x.replace(":)", "🙂").replace(':(', "🙁")
    return x

main()
