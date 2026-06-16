from pathlib import Path
from PIL import Image, features
import os


'''
use ffmpeg for audio/visual

use PIL for images


'''

class ImageIR:
    '''
    Uses Pillow image class to instantiate
    '''
    def __init__(self, img_path) -> None:
        img = Image.open(img_path)
        img = img.convert("RGBA")
        pixels = list(img.get_flattened_data())

        self.size = img.size
        self.pixels = pixels
        self.mode = "RGBA"

valid_extensions = set(["jpeg", "png", "webp"])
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
def save_image_ir(image_ir: ImageIR, output_path: str, output_format: str):
    width, height = image_ir.size

    img = Image.new("RGBA", (width, height))

    img.putdata(image_ir.pixels)


    if output_format.lower() in ("jpg", "jpeg"):
        color = (255, 255, 255, 255)
        background = Image.new(
            "RGBA",
            (width, height),
            color=color
        )
        img = Image.alpha_composite(background, img)
        img = img.convert("RGB")

    img.save(output_path, format=output_format.lower())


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
                print(f"{path} is not a supported image")
                return False
        return True
    except Exception as e:
        print(e)
        return False

def format_from_extension(path):
    file, ext = os.path.splitext(path)
    ext = ext[1:]
    if ext == "jpg":
        ext = "jpeg"
    return ext
    

def convert(input_path, output_path):

    output_format = format_from_extension(output_path)

    ir = ImageIR(file_path)

    save_image_ir(
        ir,
        output_path,
        output_format
    )


'''
Assumes valid image
'''
def check_file_format(file_path: str):
    with Image.open(file_path) as img:
        return img.format.lower()


if __name__ == "__main__":
    file_path = "/home/majosh/Coding_projects/mass_convert/search.jpg"
    output =    "/home/majosh/Coding_projects/mass_convert/search.webp"

    # print(is_valid_image(file_path))
    # print(check_file_format(file_path))
    # img = Image.open(file_path)
    # print(f"This is information: bands {img.getbands()}\nthis is modes: {img.mode}")
    # print("counter")
    #
    # ir = ImageIR(file_path)
    # print(ir.pixels)
    if not is_valid_image(file_path):
        print("not valid image")
        exit(1)
    if not check_file_format(file_path):
        print("not valid format")
        exit(1)

    print("Starting Convert...")
    convert(file_path, output)
    print("Done!")





'''
**BUGLIST**

If a file has extension .jpg but is actually a png
and the user wants a jpg, what should the name of the new converted image be?





'''


'''
Image conversion Tradeoffs

Don't understand too well but
Different image types can have different underlying ways of representing the image
Don't necessarily know which is best, so might make a normalized one
(possibly would want to have a compression tool)

I think largely try to keep same mode, maybe do warnings if have to change the mode?





'''

'''
Weird system idea

Basically want to have a relationship from one thing to all other things
like
png could go from jpg, or webp, or ppm, etc.

For png to jpg specifically, there is a problem relationship
How is it possilble to outline these weird dependeices for a relatinoship

Solution that was given
Look into IR, used in compilers 

PNG → JPG
JPG → PNG
WebP → PNG
transparent PNG → JPG
JPG → WebP
'''






