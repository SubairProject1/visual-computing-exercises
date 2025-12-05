import numpy as np
import scipy.ndimage
from PIL import Image

import utils


def read_img(inp:str) -> Image.Image:
    """
        Returns a PIL Image given by its input path.
    """
    img =  Image.open(inp)
    return img

def convert(img:Image.Image) -> np.ndarray:
    """
        Converts a PIL image [0,255] to a numpy array [0,1].
    """
    ### STUDENT CODE

    img_array = np.array(img)
    out = img_array / 255.0

    ### END STUDENT CODE

    return out

def switch_channels(img:np.ndarray) -> np.ndarray:
    """
        Swaps the red and green channel of a RGB image given by a numpy array.
    """
    ### STUDENT CODE

    out = img.copy()
    out[:, :, [0, 1]] = img[:, :, [1, 0]]

    ### END STUDENT CODE

    return out

def image_mark_green(img:np.ndarray) -> np.ndarray:
    """
        returns a numpy-array (HxW) with 1 where the green channel of the input image is greater or equal than 0.7, otherwise zero.
    """
    ### STUDENT CODE

    mask = img[:, :, 1] >= 0.7

    ### END STUDENT CODE

    return mask


def image_masked(img:np.ndarray, mask:np.ndarray) -> np.ndarray:
    """
        sets the pixels of the input image to zero where the mask is 1.
    """
    ### STUDENT CODE

    # Ensure img and mask have compatible shapes
    if img.shape[:2] != mask.shape:
        raise ValueError("The shape of img and mask must be compatible.")

    out = img * (~mask)[:, :, np.newaxis]

    ### END STUDENT CODE

    return out

def grayscale(img:np.ndarray) -> np.ndarray:
    """
        Returns a grayscale image of the input. Use utils.rgb2gray().
    """
    ### STUDENT CODE

    out = utils.rgb2gray(img)

    ### END STUDENT CODE

    return out

def cut_and_reshape(img_gray:np.ndarray) -> np.ndarray:
    """
        Cuts the image in half (x-dim) and stacks it together in y-dim.
    """
    ### STUDENT CODE

    height, width = img_gray.shape
    half_width = width // 2

    left_half = img_gray[:, :half_width]
    right_half = img_gray[:, half_width:]

    out = np.vstack((right_half, left_half))

    ### END STUDENT CODE

    return out

def filter_image(img:np.ndarray) -> np.ndarray:
    """
        filters the image with the gaussian kernel given below. 
    """
    gaussian = utils.gauss_filter(5, 2)

    ### STUDENT CODE

    height, width, channels = img.shape
    kernel_size = gaussian.shape[0]
    pad = kernel_size // 2

    padded_img = np.pad(img, ((pad, pad), (pad, pad), (0, 0)), mode='constant', constant_values=0)

    out = np.zeros((height, width, channels), dtype=np.float32)
    for y in range(height):
        for x in range(width):
            for c in range(channels):
                region = padded_img[y:y + kernel_size, x:x + kernel_size, c]
                out[y, x, c] = np.sum(region * gaussian)

    return out

    ### END STUDENT CODE

    return out

def horizontal_edges(img:np.ndarray) -> np.ndarray:
    """
        Defines a sobel kernel to extract horizontal edges and convolves the image with it.
    """
    ### STUDENT CODE

    sobel_filter = np.array([[1, 2, 1], 
                             [0, 0, 0], 
                             [-1, -2, -1]])

    out = scipy.ndimage.correlate(img, sobel_filter, mode='constant', cval=0.0)
        
    ### END STUDENT CODE

    return out
