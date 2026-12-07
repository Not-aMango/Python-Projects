from PIL import Image
from tkinter import filedialog
from pathlib import Path
from colorama import Fore, Back, Style, just_fix_windows_console

class Image_Ascii():
    def __init__(self):
        just_fix_windows_console()
        print()
        print(Fore.GREEN + ' Enter Image Path' + Style.RESET_ALL)
        image_path = filedialog.askopenfilename(title='Enter Image directory', initialdir=Path.home(),
                                                filetypes=[('Image files', '*.jpg *.png *.jpeg *.webp'),
                                                           ('All files', '*.*')])
        print(Fore.RED + f" Image_Path: {image_path}" + Style.RESET_ALL)

        self.image = Image.open(image_path).convert('RGBA')
        self.new_size = None

        self.characters = int(input(Fore.GREEN + f' Enter Characters per line (200 average quality, 250 ideal quality , 300 for a better quality, 350/400 for best quality): ' + Style.RESET_ALL).strip())
        self.version = input(Fore.GREEN + ' Do you want a colored version [y/N]: ' + Style.RESET_ALL).lower()

        self.brightness_values = []
        self.chars = " .'`^,:;Il!i<~+_-?[}{1)(|/tfjrxuvczXYJCLQ0OZmwqpdbkhao*#MW&8%B@$"
        self.colors = []


    def resizer(self):
        size = self.image.size
        self.new_size = (self.characters,round(self.characters/size[0] * size[1] * 0.45))
        self.image = self.image.resize(self.new_size).convert('RGBA')

    def get_brightness(self):
        for y in range(self.new_size[1]):
            for x in range(self.new_size[0]):
                pixel = self.image.getpixel((x,y))
                r,g,b,a = pixel
                self.colors.append((r,g,b,a))
                brightness = 0.299*r + 0.587*g + 0.114*b
                self.brightness_values.append(round(brightness))

    def ascii_generator_uncolored(self):
        i = 0
        for y in range(self.new_size[1]):
            for x in range(self.new_size[0]):
                pixel = self.brightness_values[i]
                char = pixel // 4
                print(self.chars[char], end='')
                i += 1
            print()

    def ascii_generator_colored(self):
        i = 0
        for y in range(self.new_size[1]):
            for x in range(self.new_size[0]):
                pixel = self.brightness_values[i]
                r,g,b,a = self.colors[i]
                char = pixel//4
                print(f'\033[38;2;{r};{g};{b}m{self.chars[char]}',end='')
                i+=1
            print()
        print('\033[0m', end='')


    def run(self):
        self.resizer()
        self.get_brightness()
        if self.version == 'y':self.ascii_generator_colored()
        else:self.ascii_generator_uncolored()

if __name__ == '__main__':
    try: Image_Ascii().run()
    except KeyboardInterrupt:
        print("Exiting run")
    except Exception as e:
        print(e)
        print("Exiting run")