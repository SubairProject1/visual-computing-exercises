# Copyright TU Wien (2022) - EVC: Task3
# Computer Vision Lab
# Institute of Computer Graphics and Algorithms

import numpy as np

def evc_compute_binary(input_image: np.ndarray, x: float, top: int) -> np.ndarray:
    """ evc_compute_binary computes a binary image with the specified threshold x.
    
      INPUT
      input_image ... RGB image
      x           ... scalar threshold
      top         ... if 0, the output should be inverted such that 0 becomes 1
                      and 1 becomes 0.
      OUTPUT
      result      ... binary RGB image which must contain either zeros or ones. The
                      result has to be of type float! Make sure that all three
                      channels are preserved (the operation has to be performed on
                      every channel)."""


    ### STUDENT CODE

    binary_img = np.array(input_image, dtype=float)
    binary_img[binary_img <= x] = 0
    binary_img[binary_img > x] = 1

    if top == 0:
      result = 1 - binary_img
    else:
      result = binary_img

    ### END STUDENT CODE


    return result