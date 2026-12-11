from convert_image import convert_image
from PIL import ImageSequence
from PIL.Image import Image
import sys
import time


def get_gif_frames(img: Image) -> list[Image]:
    return [f.copy() for f in ImageSequence.Iterator(img)]

def convert_gif(gif: list[Image], width: int) -> str:

    for frame in range(len(gif)):
        duration = gif[frame].info['duration'] / 1000
        gif[frame] = (convert_image(gif[frame], width), duration)

    try:
        while True:
            for ascii_frame in gif:
                sys.stdout.write("\x1b[H")
                sys.stdout.write(ascii_frame[0])
                sys.stdout.flush()

                time.sleep(ascii_frame[1])

    except KeyboardInterrupt:
        pass
        
    finally:
        sys.stdout.write("\x1b[?25h")
        sys.stdout.flush()