#параметры камеры и преобразование вершин в экранные координаты
from matrix import Matrix4

CAMERA_POSITION = (0.0, 0.0, 5.0)
CAMERA_TARGET = (0.0, 0.0, 0.0)
CAMERA_UP = (0.0, 1.0, 0.0)

FIELD_OF_VIEW = 60.0
NEAR_PLANE = 0.1
FAR_PLANE = 100.0


def create_view_matrix():
    return Matrix4.look_at(CAMERA_POSITION, CAMERA_TARGET, CAMERA_UP)


def create_projection_matrix(width, height):
    aspect_ratio = width / height
    return Matrix4.perspective(
        FIELD_OF_VIEW, aspect_ratio, NEAR_PLANE, FAR_PLANE
    )


def project_vertex(vertex_position, mvp_matrix, width, height):
    #возвращает экранную точку или None, если вершина за камерой
    clip = mvp_matrix.transform([
        vertex_position[0], vertex_position[1], vertex_position[2], 1.0
    ])

    #при w <= 0 точка находится на плоскости камеры или за ней.
    #деление на такое w перевернуло бы изображение или вызвало схлопывание.
    if clip[3] <= 1e-8:
        return None

    ndc_x = clip[0] / clip[3]
    ndc_y = clip[1] / clip[3]

    # Мировая ось Y направлена вверх, экранная — вниз.
    screen_x = int((ndc_x + 1.0) * 0.5 * (width - 1))
    screen_y = int((1.0 - ndc_y) * 0.5 * (height - 1))
    return screen_x, screen_y
