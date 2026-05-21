import emoji

def main():

    text_emo = input("Output: ")

    print(emoji.emojize(f"Output: {text_emo}", language="alias"))

main()
