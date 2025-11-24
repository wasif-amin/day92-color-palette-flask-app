from PIL import Image
from collections import Counter
import os


def find_most_common_colors(image_path, num_colors=8):
    """
    Analyzes an image and returns the most frequent RGB colors.
    """
    try:

        img = Image.open(image_path)
    except Exception as e:
        print(f"Error opening image: {e}")
        return []


    if img.mode != 'RGB':
        img = img.convert('RGB')

    pixel_data = list(img.getdata())

    color_counts = Counter(pixel_data)
    most_common = color_counts.most_common(num_colors)

    return most_common
