def main():
    twitter = input("Input: ")
    word = shorten(twitter)
    print(word)


def shorten(word):
    twttr = [letter for letter in word if letter not in ["a","e","i","o","u","A","E","I","O","U"] ]
    return ''.join(twttr)

if __name__ == "__main__":
    main()
