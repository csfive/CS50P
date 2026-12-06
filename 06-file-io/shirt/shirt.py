import os
import sys

from PIL import Image, ImageOps

if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
if len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")

input_path = sys.argv[1]
output_path = sys.argv[2]

valid_exts = (".jpg", ".jpeg", ".png")
input_ext = os.path.splitext(input_path)[1].lower()
output_ext = os.path.splitext(output_path)[1].lower()

if input_ext not in valid_exts:
    sys.exit("Invalid input")
if output_ext not in valid_exts:
    sys.exit("Invalid output")
if input_ext != output_ext:
    sys.exit("Input and output have different extensions")

try:
    with Image.open(input_path) as photo, Image.open("shirt.png") as shirt:
        fitted = ImageOps.fit(photo, shirt.size)
        fitted.paste(shirt, shirt)
        fitted.save(output_path)
except FileNotFoundError:
    sys.exit("Input does not exist")
