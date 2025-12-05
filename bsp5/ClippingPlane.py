# Copyright TU Wien (2022) - EVC: Task5
# Institute of Computer Graphics and Algorithms.

from typing import List
import numpy as np

class ClippingPlane:

    def __init__(self, plane : np.ndarray):
        """ plane     ... plane stored in Hessian normal form as a 1x4 vector"""
        self.plane = plane
    
    def inside(self, pos : np.ndarray) -> bool:
        """Checks if a given point lies behind the plane (opposite direction
        of normal vector). Points lying on the plane are considered to be
        inside.
        position  ... homogeneous position with 4 components
        return res... logical value which indicates if the point is
                      inside or not """

        ### STUDENT CODE
        # TODO 2: Implement this function.
        # HINT:   You can access the plane property via self.plane.
        # NOTE:   The following lines can be removed. They prevent the framework
        #         from crashing.

        # A point v lies inside a plane p if:       v · p < 0
        # A point v lies on the plane p if:         v · p == 0
        # A point v lies outside the plane p if:    v · p > 0

        # True if inside or on the plane, False if outside
        res = np.dot(pos, self.plane) > 0 

        ### END STUDENT CODE


        return res

    def intersect(self, pos1 : np.ndarray, pos2 : np.ndarray) -> float:
        """ Intersects the plane with a line between pos1 and pos2.
        pos1      ... homogeneous position with 4 components
        pos2      ... homogeneous position with 4 components
        return t  ... normalized intersection value t in [0, 1]"""

        ### STUDENT CODE
        # TODO 2: Implement this function.
        # HINT:   You can access the plane property via self.plane.
        # NOTE:   The following lines can be removed. They prevent the framework
        #         from crashing.

        # Following formula is used to compute the intersection t (between plane and line):
        # ((1 −t) ·a + t · b) · p = 0

        # l_a = a * p
        l_a = np.dot(pos1, self.plane)

        # l_b = b * p
        l_b = np.dot(pos2, self.plane)

        # t = l_a / (l_a - l_b)
        if l_a == l_b:  
            return 0 # paralle to plane, no intersection            
        t = l_a / (l_a - l_b) 

        if self.inside(pos1):
            t -= 1e-6
        else:
            t += 1e-6

        ### END STUDENT CODE


        return t
    
    @staticmethod
    def get_clipping_planes() -> List:
        """creates and returns a list of the six Clipping planes defined in the task description."""

        ### STUDENT CODE
        # TODO 2: Define the correct clip planes.
        # NOTE:   The following lines can be removed. They prevent the framework
        #         from crashing.

        # The clipping volume is a cube centered at the origin (0,0,0) in clip space.
        # The cube has a side length of 2, meaning it extends from -1 to 1 along all axes (x, y, z).

        res = [
            ClippingPlane(np.array([1, 0, 0, 1])),
            ClippingPlane(np.array([-1, 0, 0, 1])),
            ClippingPlane(np.array([0, 1, 0, 1])),
            ClippingPlane(np.array([0, -1, 0, 1])),
            ClippingPlane(np.array([0, 0, 1, 1])),
            ClippingPlane(np.array([0, 0, -1, 1]))
        ]

        ### END STUDENT CODE

        
        return res

