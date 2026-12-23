#рендер куба

from PIL import Image


BACKGROUND_COLOR = (18, 22, 32)
EDGE_COLOR = (90, 220, 255)


def draw_line_bresenham(pixels, width, height, start, end, color):
    x0, y0 = start
    x1, y1 = end

    delta_x = abs(x1 - x0)
    step_x = 1 if x0 < x1 else -1
    delta_y = -abs(y1 - y0)
    step_y = 1 if y0 < y1 else -1
    error = delta_x + delta_y

    while True:
        if 0 <= x0 < width and 0 <= y0 < height:
            pixels[y0 * width + x0] = color

        if x0 == x1 and y0 == y1:
            break

        doubled_error = 2 * error
        if doubled_error >= delta_y:
            error += delta_y
            x0 += step_x
        if doubled_error <= delta_x:
            error += delta_x
            y0 += step_y


def render_wireframe(mesh, mvp_matrix, width, height):
    
    from camera import project_vertex
    from mesh import get_unique_edges

    pixels = [BACKGROUND_COLOR] * (width * height)
    projected_vertices = [project_vertex(vertex.position, mvp_matrix, width, height) for vertex in mesh.vertices]

    for first_index, second_index in get_unique_edges(mesh):
        first = projected_vertices[first_index]
        second = projected_vertices[second_index]

        # Если хотя бы один конец за камерой, ребро пропускается.для заданной сцены (камера далеко от куба) все вершины перед камерой.
        if first is None or second is None:
            continue

        draw_line_bresenham(pixels, width, height, first, second, EDGE_COLOR)

    image = Image.new("RGB", (width, height))
    image.putdata(pixels)
    return image
