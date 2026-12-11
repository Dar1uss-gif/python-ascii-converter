from PIL import Image
from pathlib import Path
import sys


def convert_image(image: Image, width) -> str:
    symbols = "@#S08Xx+=-;:,.  "
    width = int(width)

    grey_img = image.convert('L')
    org_width, org_height = grey_img.size
    height = round(int(width) * (org_height/org_width) * 0.5)
    grey_img = grey_img.resize((width, height))
    width, height = grey_img.size
        
    ascii_img = []

    for y in range(height):
        row = []
        for x in range(width):
            pixel_value = grey_img.getpixel((x, y))
            index = pixel_value * (len(symbols) - 1) // 255
            row.append(symbols[index])
        ascii_img.append(''.join(row))

    return '\n'.join(ascii_img)

if __name__ == '__main__':

    try:
        img = Path(sys.argv[1])

        if img.suffix == '.gif':
            print(f'{img.name} is a gif')

        else:
            width = sys.argv[2]
            print(convert_image(Image.open(img), width))

    except FileNotFoundError:
        print('[red]Error:[/red] File not found')