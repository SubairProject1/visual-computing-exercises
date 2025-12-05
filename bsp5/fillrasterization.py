# Copyright TU Wien (2022) - EVC: Task5
# Institute of Computer Graphics and Algorithms.

import numpy as np
from numpy.matlib import repmat

from MeshVertex import MeshVertex
from Framebuffer import Framebuffer
from MeshVertex import MeshVertex

def fill_rasterization(mesh : MeshVertex, framebuffer : Framebuffer):
    """ applies the fill rasterization algorithm. Draws a mesh to the Framebuffer."""

    for i in range(mesh.faces.shape[0]):
        v1 = mesh.get_face(i).get_vertex(0)
        for j in range(mesh.faces[i][0]-1):
            i, j = np.array(i).reshape(np.asarray(i).size), np.array(j).reshape(np.asarray(j).size)

            v2 = mesh.get_face(i).get_vertex(j)
            v3 = mesh.get_face(i).get_vertex(j+1)
            draw_triangle(framebuffer, v1, v2, v3)


def line_eq(A : float, B : float, C : float, x : float, y : float) -> float:
    """defines the line equation described by the provided parameters and
        returns the distance of a point (x, y) to this line.
        A    ... line equation parameter 1
        B    ... line equation parameter 2
        C    ... line equation parameter 3
        x    ... x coordinate of point to test against the line
        y    ... y coordinate of point to test against the line
        res  ... distance of the point (x, y) to the line (A, B, C)."""

    ### STUDENT CODE
    # TODO 3:   Implement this function.
    # NOTE:     The following lines can be removed. They prevent the framework
    #           from crashing.


    # The line equation is defined as: A * x + B * y + C = 0
    # Calculate the distance of the point (x, y) to the line
    res = A * x + B * y + C

    ### END STUDENT CODE


    return res

def draw_triangle(framebuffer : Framebuffer, v1 : MeshVertex, v2 : MeshVertex, v3 : MeshVertex):
    """ draws a triangle defined by v1,v2,v3 to the given framebuffer"""
    
    x1, y1, depth1 = v1.get_screen_coordinates()
    x2, y2, depth2 = v2.get_screen_coordinates()
    x3, y3, depth3 = v3.get_screen_coordinates()

    col1 = v1.get_color()
    col2 = v2.get_color()
    col3 = v3.get_color()

    # calc triangle area * 2
    a = ((x3-x1)*(y2-y1) - (x2-x1)*(y3-y1))

    if not np.isclose(a, 0):
        # Swap order of clockwise triangle to make them counter-clockwise
        if a < 0:
            t = x2
            x2 = x3 
            x3 = t

            t = y2
            y2 = y3
            y3 = t

            t = depth2
            depth2 = depth3
            depth3 = t

            t = col2
            col2 = col3
            col3 = t

        ### STUDENT CODE
        # TODO 3: Implement this function.
        # HINT:   Don't forget to implement the function lineEq!
        #         Read the instructions and tutorial.py for further explanations!
        # BONUS:  Solve this task without using loops.

        # Calculate the edge vectors
        e1 = np.array([x3 - x2, y3 - y2])
        e2 = np.array([x1 - x3, y1 - y3])
        e3 = np.array([x2 - x1, y2 - y1])

        # Derive line equation coefficients (A*x + B*y + C = 0) for each edge
        A1, B1 = -e1[1], e1[0]
        A2, B2 = -e2[1], e2[0]
        A3, B3 = -e3[1], e3[0]

        # Compute C values using a point on each edge
        C1 = -A1 * x2 - B1 * y2
        C2 = -A2 * x3 - B2 * y3
        C3 = -A3 * x1 - B3 * y1

        # Create a 2D grid of pixel coordinates within the triangle's bounding box
        x_min = int(min(x1, x2, x3))
        x_max = int(max(x1, x2, x3))
        y_min = int(min(y1, y2, y3))
        y_max = int(max(y1, y2, y3))

        x_range = np.arange(x_min, x_max + 1)
        y_range = np.arange(y_min, y_max + 1)
        X, Y = np.meshgrid(x_range, y_range)  # mesh of pixel positions

        # Create a grid of pixel coordinates within the bounding box of the triangle
        x_min = int(min(x1, x2, x3))
        x_max = int(max(x1, x2, x3))
        y_min = int(min(y1, y2, y3))
        y_max = int(max(y1, y2, y3))

        x_range = np.arange(x_min, x_max + 1)
        y_range = np.arange(y_min, y_max + 1)
        X, Y = np.meshgrid(x_range, y_range)

        if(A1 != 0 or B1 != 0):
            # Calculate distances to the edges
            d1 = line_eq(A1, B1, C1, X, Y)

        if(A2 != 0 or B2 != 0):
            d2 = line_eq(A2, B2, C2, X, Y)

        if(A3 != 0 or B3 != 0):
            d3 = line_eq(A3, B3, C3, X, Y)

        # Pixels are inside the triangle if all edge functions are <= 0 
        inside = (d1 <= 0) & (d2 <= 0) & (d3 <= 0)

        # Precompute barycentric normalization factors for alpha, beta, gamma
        O1_v1 = line_eq(A1, B1, C1, x1, y1)  # value of edge function at vertex 1
        O2_v2 = line_eq(A2, B2, C2, x2, y2)
        O3_v3 = line_eq(A3, B3, C3, x3, y3)

        f1 = 1.0 / O1_v1
        f2 = 1.0 / O2_v2
        f3 = 1.0 / O3_v3

        # Evaluate barycentric coordinates across the entire grid
        alpha = d1 * f1
        beta  = d2 * f2
        gamma = d3 * f3

        # Extract only the pixel coordinates that lie inside the triangle
        indices = np.where(inside)
        x_coords = X[indices]
        y_coords = Y[indices]

        # Select barycentric weights for the inside pixels
        alpha = alpha[indices]
        beta  = beta[indices]
        gamma = gamma[indices]

        # Interpolate per-pixel color and depth using barycentric coordinates
        colors = alpha[:, None] * col1 + beta[:, None] * col2 + gamma[:, None] * col3
        depths = alpha * depth1 + beta * depth2 + gamma * depth3

        # Set only the visible pixels in the framebuffer
        if x_coords.size > 0:
            framebuffer.set_pixel(x_coords, y_coords, depths, colors)

        ### END STUDENT CODE

