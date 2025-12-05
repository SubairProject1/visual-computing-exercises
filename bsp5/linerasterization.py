# Copyright TU Wien (2022) - EVC: Task 5
# Institute of Computer Graphics and Algorithms.

import numpy as np
from numpy.matlib import repmat

from Mesh import Mesh
from Framebuffer import Framebuffer
from MeshVertex import MeshVertex

def line_rasterization(mesh : Mesh, framebuffer : Framebuffer):
    """ iterates over all faces of mesh and draws lines between
        their vertices.
        mesh                  ... mesh object to rasterize
        framebuffer           ... framebuffer"""

    for i in range(mesh.faces.shape[0]):
        for j in range(mesh.faces[i][0]):
            i, j = np.array(i).reshape(np.asarray(i).size), np.array(j).reshape(np.asarray(j).size)

            v1 = mesh.get_face(i).get_vertex(j)
            v2 = mesh.get_face(i).get_vertex(np.remainder(j + 1, mesh.faces[i]))
            draw_line(framebuffer, v1, v2)

def draw_line(framebuffer : Framebuffer, v1 : MeshVertex, v2 : MeshVertex):
    """ draws a line between v1 and v2 into the framebuffer using the
        DDA algorithm.
        framebuffer           ... framebuffer
        v1                    ... vertex 1
        v2                    ... vertex 2"""

    x1, y1, depth1 = v1.get_screen_coordinates()
    x2, y2, depth2 = v2.get_screen_coordinates()

    ### STUDENT CODE
    ### TO DO 1: Implement the DDA algorithms to draw a line from v1 to v2 to the given Framebuffer

    enableBONUS = True

    if enableBONUS:
        # Get vertex colors (RGB arrays of shape (3,))
        color1 = v1.get_color()
        color2 = v2.get_color()

        # Compute differences in x and y directions
        dx = x2 - x1
        dy = y2 - y1

        # Determine how many interpolation steps are needed
        steps = int(max(abs(dx), abs(dy)))

        if steps <= 0:
            # If steps is 0 or negative, just set the pixel at the first vertex
            framebuffer.set_pixel(np.round(x1), np.round(y1), depth1, color1)
            return

        # Create a 1D array of interpolation factors t in range [0, 1]
        # [0, 1/steps, 2/steps, ..., 1]
        t = np.arange(steps + 1) / steps  # shape: (steps + 1,)

        # Interpolate x, y and depth using MeshVertex.mix (returns arrays of shape (steps + 1,))
        # np.full_like(a, b) creates an array of the same shape as a filled with b
        x = MeshVertex.mix(np.full_like(t, x1), np.full_like(t, x2), t)
        y = MeshVertex.mix(np.full_like(t, y1), np.full_like(t, y2), t)
        depth = MeshVertex.mix(np.full_like(t, depth1), np.full_like(t, depth2), t)

        # Interpolate color (broadcasting t to shape (steps + 1, 1))
        # np.tile(color1, (steps + 1, 1)) creates a (steps + 1, 3) array
        color = MeshVertex.mix(
            np.tile(color1, (steps + 1, 1)),
            np.tile(color2, (steps + 1, 1)),
            t[:, None]
        )

        framebuffer.set_pixel(np.round(x), np.round(y), depth, color)
        return
    

    # Get the colors at the two endpoints (vertices)
    color1 = v1.get_color()
    color2 = v2.get_color()

    # Calculate the differences in x and y coordinates
    dx = x2 - x1
    dy = y2 - y1

    # Determine the number of interpolation steps needed 
    # This ensures smooth transitions in the line drawing process
    steps = int(max(abs(dx), abs(dy)))

    if steps <= 0:
        # If steps is 0 or negative, just set the pixel at the first vertex
        framebuffer.set_pixel(np.round(x1), np.round(y1), depth1, color1)
        return

    # Compute the incremental changes per step for x and y coordinates
    x_inc = dx / steps
    y_inc = dy / steps

    # Initialize starting position at the first endpoint
    x = np.array(x1)
    y = np.array(y1)

    # Iterate through each step to interpolate color and depth values
    for _ in range(steps + 1):

        # Update the current position by adding the incremental changes
        t = _ / steps

        # Perform linear interpolation between the two vertex colors
        # Progresses from 0 to 1
        color = MeshVertex.mix(color1, color2, np.array(t))

        # Similarly, interpolate the depth values for depth buffering
        depth = MeshVertex.mix(depth1, depth2, np.array(t))

        # Round coordinates to ensure valid pixel positions
        # Then set the interpolated color and depth in the framebuffer
        framebuffer.set_pixel(np.round(x), np.round(y), depth, color)

        x += x_inc
        y += y_inc

    ### END STUDENT CODE

