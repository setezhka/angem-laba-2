from dataclasses import dataclass

@dataclass
class Vertex:
    position: tuple
    normal: tuple = (0.0, 0.0, 0.0)


@dataclass
class Mesh:
    vertices: list
    triangles: list
    edges: list


def create_cube():
    vertices = [
        Vertex((-1, -1, -1)),
        Vertex(( 1, -1, -1)),
        Vertex(( 1,  1, -1)),
        Vertex((-1,  1, -1)),
        Vertex((-1, -1,  1)),
        Vertex(( 1, -1,  1)),
        Vertex(( 1,  1,  1)),
        Vertex((-1,  1,  1)),
    ]

    triangles = [
        (0, 2, 1), (0, 3, 2),
        (4, 5, 6), (4, 6, 7),
        (0, 1, 5), (0, 5, 4),
        (3, 7, 6), (3, 6, 2),
        (0, 4, 7), (0, 7, 3),
        (1, 2, 6), (1, 6, 5),
    ]

    edges = [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (4, 5), (5, 6), (6, 7), (7, 4),
        (0, 4), (1, 5), (2, 6), (3, 7),
    ]

    return Mesh(vertices, triangles, edges)


def get_unique_edges(mesh):
    #возвращаем только ребра
    return mesh.edges
