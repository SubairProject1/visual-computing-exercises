from typing import Tuple
import numpy as np
    
def define_structures() -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
        Defines the two vectors v1 and v2 as well as the matrix M determined by your matriculation number.
    """
    ### STUDENT CODE

    M: str = '12321260'

    v1 = np.array([int(M[3]), 
                   int(M[0]), 
                   int(M[2])])

    v2 = np.array([int(M[5]), 
                   int(M[1]), 
                   int(M[4])])
    
    M = np.array([[int(M[3]), int(M[1]), int(M[2])],
                  [int(M[1]), int(M[6]), int(M[0])],
                  [int(M[4]), int(M[7]), int(M[5])]])
    
    ### END STUDENT CODE

    return v1, v2, M

def sequence(M : np.ndarray) -> np.ndarray:
    """
        Defines a vector given by the minimum and maximum digit of your matriculation number. Step size = 0.25.
    """
    ### STUDENT CODE

    minNum = np.min(M)
    maxNum = np.max(M)

    step: int = 0.25
    result = np.arange(minNum, maxNum + step, step) # upper boundary is exlusive, therefore making it inclusive myself

    ### END STUDENT CODE

    return result

def matrix(M : np.ndarray) -> np.ndarray:
    """
        Defines the 15x9 block matrix as described in the task description.
    """
    ### STUDENT CODE

    blackfld = np.array([[int(M[3]), int(M[1]), int(M[2])],
                         [int(M[1]), int(M[6]), int(M[0])],
                         [int(M[4]), int(M[7]), int(M[5])]])

    r = np.zeros((15,9), dtype=int)

    # Set the first chessboard row
    r[:3, :3] = blackfld
    r[:3, 6:] = blackfld

    # Set the second chessboard row
    r[3:6, 3:6] = blackfld

    # Copy-paste for the rest to create chessboard pattern
    r[6:9, :] = r[:3, :]    # 3rd row
    r[9:12, :] = r[3:6, :]  # 4th row
    r[12:15, :] = r[:3, :]  # 5th row

    ### END STUDENT CODE

    return r


def dot_product(v1:np.ndarray, v2:np.ndarray) -> float:
    """
        Dot product of v1 and v2.
    """
    ### STUDENT CODE

    if len(v1) != len(v2):
        raise ValueError("v1 and v2 must have the same length")

    r: int = 0
    for i in range(len(v1)): 
        r += v1[i] * v2[i]

    ### END STUDENT CODE

    return r

def cross_product(v1:np.ndarray, v2:np.ndarray) -> np.ndarray:
    """
        Cross product of v1 and v2.
    """
    ### STUDENT CODE

    if len(v1) != 3 or len(v2) != 3:
        raise ValueError("v1 and v2 must both be 3-dimensional vectors")
    
    r = np.array([
        v1[1] * v2[2] - v1[2] * v2[1],  # x
        v1[2] * v2[0] - v1[0] * v2[2],  # y
        v1[0] * v2[1] - v1[1] * v2[0]   # z
    ], dtype=int)

    ### END STUDENT CODE

    return r

def vector_X_matrix(v:np.ndarray, M:np.ndarray) -> np.ndarray:
    """
        Defines the vector-matrix multiplication v*M.
    """
    ### STUDENT CODE

    rows, cols = M.shape

    if v.shape[0] != M.shape[0]:
        raise ValueError("Vector length must match number of matrix rows.")

    r = np.zeros(cols, dtype=int)

    for col in range(cols):
        for row in range(rows):
            r[col] += v[row] * M[row, col]

    ### END STUDENT CODE

    return r

def matrix_X_vector(M:np.ndarray, v:np.ndarray) -> np.ndarray:
    """
        Defines the matrix-vector multiplication M*v.
    """
    ### STUDENT CODE

    rows, cols = M.shape

    if M.shape[1] != v.shape[0]:
        raise ValueError("Matrix columns must match vector length for matrix-vector multiplication.")

    r = np.zeros(rows, dtype=int)

    for row in range(rows):
        for col in range(cols):
            r[row] += M[row, col] * v[col]

    ### END STUDENT CODE

    return r

def matrix_X_matrix(M1:np.ndarray, M2:np.ndarray) -> np.ndarray:
    """
        Defines the matrix multiplication M1*M2.
    """
    ### STUDENT CODE
    
    rows_M1, cols_M1 = M1.shape
    rows_M2, cols_M2 = M2.shape

    if cols_M1 != rows_M2:
        raise ValueError("Matrix multiplication not possible: M1 columns must match M2 rows")

    r = np.zeros((rows_M1, cols_M2), dtype=int)

    for row in range(rows_M1):
        for col in range(cols_M2):
            for k in range(cols_M1):
                r[row, col] += M1[row, k] * M2[k, col]

    ### END STUDENT CODE

    return r

def matrix_Xc_matrix(M1:np.ndarray, M2:np.ndarray) -> np.ndarray:
    """
        Defines the element-wise matrix multiplication M1*M2 (Hadamard Product).
    """
    ### STUDENT CODE
    
    rows, cols = M1.shape

    if M1.shape != M2.shape:
        raise ValueError("Element-wise matrix multplication not possible: M1 shape and M2 shape must match")

    r = np.zeros((rows, cols), dtype=int)

    for i in range(rows):
        for j in range(cols):
            r[i, j] = M1[i, j] * M2[i, j]
            

    ### END STUDENT CODE
    
    return r
