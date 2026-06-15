from pathlib import Path
from PIL import Image, features
import os


'''
use ffmpeg for audio/visual

use PIL for images


'''

valid_extensions = set(["jpg", "png", "webp"])
'''
probably want to have stuff to pdf?

i'm not sure how useful gif 
will be

might want to into tiff


'''



'''
Converts a given file(given by img)
into a different file type(given by extension)
Assumes that extension has a "." at the start
'''
def convert_into(img_path: str, extension: str):
    img = Image.open(img_path)

    file, _ = os.path.splitext(img_path)
    img.save(file + extension)




'''
Checks to see if file exists, correct formatting
Returns true if valid image
'''
def is_valid_image(file_path: str):
    path = Path(file_path)

    if not path.exists() or not path.is_file():
        return False

    try:
        with Image.open(path) as img:
            img.verify()
            if img.format.lower() not in valid_extensions:
                return False
        return True
    except Exception as e:
        print(e)
        return False

'''
Assumes valid image
'''
def check_file_format(file_path: str):
    with Image.open(file_path) as img:
        return img.format.lower()


if __name__ == "__main__":
    file_path = "/home/majosh/Coding_projects/mass_convert/dog.png"

    print(is_valid_image(file_path))
    print(check_file_format(file_path))
    img = Image.open(file_path)
    print(f"This is information: bands {img.getbands()}\nthis is modes: {img.mode}")
    # convert_into(file_path, ".jpg")




'''
**BUGLIST**

If a file has extension .jpg but is actually a png
and the user wants a jpg, what should the name of the new converted image be?





'''

