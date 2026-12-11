import sys
from pathlib import Path


from convert_gif import convert_gif, get_gif_frames
from convert_image import convert_image
from PIL import Image, UnidentifiedImageError

if __name__ == '__main__':
    try:
        img_path = Path(sys.argv[1])

        try:
            img = Image.open(img_path)
            width = int(sys.argv[2])

            if getattr(img, 'is_animated', False) and img.n_frames > 1:
                convert_gif(get_gif_frames(img), width)

            else:
                print(convert_image(img, width))

        except FileNotFoundError:
            print(f'fatal: {img_path.name} not found.')
            
        except IndexError:
            print("fatal: provide art size.")
            
        except UnidentifiedImageError as e:
            print("fatal: invalid image type.")
    
    except IndexError:
        print("fatal: provide image.")