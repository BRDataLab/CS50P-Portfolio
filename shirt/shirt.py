import sys
from PIL import Image, ImageOps
import os


def main():
    f1,f2 = validation()
    overlay(f1,f2)

def validation():

        if len(sys.argv)!=3:
            sys.exit("Incorrect number of arguments")

        file1 = sys.argv[1]
        file2 = sys.argv[2]

        ext1 = os.path.splitext(file1)[1].lower().lstrip('.')
        ext2 = os.path.splitext(file2)[1].lower().lstrip('.')

        valid_extensions = {"jpg", "jpeg", "png"}

        if ext1 not in valid_extensions or ext2 not in valid_extensions:
            sys.exit("Incorrect file format")

        elif ext1 != ext2:
            sys.exit("both arguements need to have the same extension")
        else:
            return file1, file2

def overlay(f1,f2):
    try:
        input_img = Image.open(f1)
        shirt = Image.open("shirt.png")

        input_img = ImageOps.fit(input_img, shirt.size)
        input_img.paste(shirt, (0, 0), shirt)
        input_img.save(f2)
        print(f"Success! Image saved as '{f2}'")

    except FileNotFoundError:
        sys.exit("File doesn't exist")




main()
