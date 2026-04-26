import numpy as np
from PIL import Image


def load_image(filepath):
    image = Image.open(filepath)
    return image.convert("RGB")


def image_to_pixels(image):
    img_array = np.array(image)
    shape = img_array.shape
    pixels = img_array.reshape(-1, 3)
    return pixels, shape


def pixels_to_image(pixels, shape):
    img_array = pixels.reshape(shape)
    return Image.fromarray(img_array.astype(np.uint8))


def save_image(image, filepath):
    image.save(filepath)
    print(f"  Gambar disimpan ke: {filepath}")


def resize_for_display(image, max_size=(500, 500)):
    image_copy = image.copy()
    image_copy.thumbnail(max_size, Image.Resampling.LANCZOS)
    return image_copy
