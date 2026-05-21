import sys
import random
from pyfiglet import Figlet

figlet = Figlet()

if len(sys.argv) == 1:
    font_types = (figlet.getFonts())
    random_font = random.choice(font_types)
    print(random_font)

elif len(sys.argv) ==3 and sys.argv[1] not in ['-f','---font']:
    sys.exit("error: missing '-f' or '---font'")


elif len(sys.argv) == 3 and sys.argv[2] not in figlet.getFonts():
    sys.exit("error: font not found")

else:
    font_command = sys.argv[2]
    text = input("Input: ")
    figlet.setFont(font= font_command)
    print(figlet.renderText(text))
