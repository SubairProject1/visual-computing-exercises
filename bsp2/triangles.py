from typing import List, Tuple

import numpy as np

def define_triangle() -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    ### STUDENT CODE

    matrStr: str = '12321260'

    P1 = np.array([
        1 + int(matrStr[2]),    #C
        -(1 + int(matrStr[0])), #A
        -(1 + int(matrStr[4]))  #E
    ], dtype=int)
    
    P2 = np.array([
        -(1 + int(matrStr[6])), #G
        -(1 + int(matrStr[1])), #B
        1 + int(matrStr[7])     #H
    ], dtype=int)

    P3 = np.array([
        -(1 + int(matrStr[3])), #D
        1 + int(matrStr[5]),    #F
        -(1 + int(matrStr[1]))  #B
    ], dtype=int)


    ### END STUDENT CODE

    return P1, P2, P3

def define_triangle_vertices(P1:np.ndarray, P2:np.ndarray, P3:np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    ### STUDENT CODE

    P1P2 = P2 - P1
    P2P3 = P3 - P2
    P3P1 = P1 - P3

    ### END STUDENT CODE

    return P1P2, P2P3, P3P1

def compute_lengths(P1P2:np.ndarray, P2P3:np.ndarray, P3P1:np.ndarray) -> List[float]:
    ### STUDENT CODE

    norms = []
    edges = [P1P2, P2P3, P3P1]
    for i in edges:
        norms.append(float(np.sum(np.pow(i, 2))**(0.5)))

    ### END STUDENT CODE

    return norms

def compute_normal_vector(P1P2:np.ndarray, P2P3:np.ndarray, P3P1:np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    ### STUDENT CODE

    P1P3: np.ndarray = -P3P1

    # Computing cross product of 2 edges originating from P1
    n = np.cross(P1P2, P1P3)
    n_normalized = n / np.linalg.norm(n)

    ### END STUDENT CODE

    return n, n_normalized

def compute_triangle_area(n:np.ndarray) -> float:
    ### STUDENT CODE

    # 1/2 * | AB * AC |
    area = 1/2 * np.linalg.norm(n)

    ### END STUDENT CODE

    return area

def compute_angles(P1P2:np.ndarray,P2P3:np.ndarray,P3P1:np.ndarray) -> Tuple[float, float, float]:
    ### STUDENT CODE

    # Calculation done with the help of the following formula:
    # cos(angle) = (a * b) / (a_length * b_length)

    # Alpha

    P1P3 = -P3P1

    alpha = np.degrees(
        np.arccos(np.dot(P1P2, P1P3) / (np.linalg.norm(P1P2) * np.linalg.norm(P1P3)))
    )

    # Beta

    P2P1 = -P1P2

    beta = np.degrees(
        np.arccos(np.dot(P2P1, P2P3) / (np.linalg.norm(P2P1) * np.linalg.norm(P2P3)))
    )

    # Gamma

    P3P2 = -P2P3

    gamma = np.degrees(
        np.arccos(np.dot(P3P1, P3P2) / (np.linalg.norm(P3P1) * np.linalg.norm(P3P2)))
    )

    ### END STUDENT CODE

    return alpha, beta, gamma

