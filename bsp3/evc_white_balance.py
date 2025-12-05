# Copyright TU Wien (2022) - EVC: Task3
# Computer Vision Lab
# Institute of Computer Graphics and Algorithms

import numpy as np

def evc_white_balance(input_image: np.ndarray, white: np.ndarray) -> np.ndarray:
    """evc_white_balance performs white balancing manually.
    
      INPUT
      input_image ... image
      white       ... a color (as RGB vector) that should become the new white
    
      OUTPUT
      result      ... result after white balance"""
    
    
    ### STUDENT CODE

    # Avoid division by zero using np.where
    scale = np.where(white != 0, 1.0 / white, 0.0)
    result = input_image * scale # divide by white value except when it's 0, value becomes 0

    ### END STUDENT CODE
    
    result = np.minimum(result, 1)
    return result
