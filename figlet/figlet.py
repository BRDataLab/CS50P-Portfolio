import sys
import random
from pyfiglet import Figlet

figlet = Figlet()

if len(sys.argv) == 1:
    font_types = (figlet.getFonts())
    random_font = random.choice(font_types)
    print(random_font)

elif len(sys.argv) >= 2 and sys.argv[1] not in ['-f','---font']:
    print("error: missing '-f' or '---font'")
    sys.exit()

elif len(sys.argv) == 3 and sys.argv[2] not in figlet.getFonts():
    print("error: font not found")
    sys.exit()


else:
    font_command = sys.argv[2]
    text = input("Input: ")
    figlet.setFont(font= font_command)
    print(figlet.renderText(text))
