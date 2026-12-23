#матрицы 4x4 и векторы для 3D-конвейера

from math import cos, sin, radians, tan, sqrt


class Matrix4:
    """матрица 4x4. векторы считаются столбцами (M * vector)"""

    def __init__(self, rows):
        if len(rows) != 4 or any(len(row) != 4 for row in rows):
            raise ValueError("матрица должна быть 4x4")
        self.rows = [[float(value) for value in row] for row in rows]

    @staticmethod
    def identity():
        return Matrix4([
            [1, 0, 0, 0],
            [0, 1, 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 1],
        ])

    def multiply(self, other):
        #перемножение матриц
        result = [[0.0] * 4 for _ in range(4)]
        for row in range(4):
            for column in range(4):
                result[row][column] = sum(self.rows[row][k] * other.rows[k][column] for k in range(4))

        return Matrix4(result)

    def transform(self, vector):
        #умножение матрицы на вектор (x, y, z, w)
        if len(vector) != 4:
            raise ValueError("Вектор должен содержать 4 эл-та")
        return [sum(self.rows[row][column] * vector[column] for column in range(4)) for row in range(4)]

    @staticmethod
    def rotation_y(angle_degrees):
        angle = radians(angle_degrees)
        c, s = cos(angle), sin(angle)
        return Matrix4([
            [c, 0, s, 0],
            [0, 1, 0, 0],
            [-s, 0, c, 0],
            [0, 0, 0, 1],
        ])

    @staticmethod
    def look_at(eye, target, up):
        """строим матрицу для камеры, направленной из eye в target"""
        forward = _normalize(_subtract(target, eye))
        side = _normalize(_cross(forward, up))
        corrected_up = _cross(side, forward)

        return Matrix4([
            [side[0], side[1], side[2], -_dot(side, eye)],
            [corrected_up[0], corrected_up[1], corrected_up[2],
             -_dot(corrected_up, eye)],
            [-forward[0], -forward[1], -forward[2], _dot(forward, eye)],
            [0, 0, 0, 1],
        ])#из мирового пр-ва в пр-во камеры

    @staticmethod
    def perspective(fov_degrees, aspect_ratio, near_plane, far_plane):
        """перспективная проекция. после неё координаты делятся на w."""
        f = 1.0 / tan(radians(fov_degrees) / 2.0)
        return Matrix4([
            [f / aspect_ratio, 0, 0, 0],
            [0, f, 0, 0],
            [0, 0, (far_plane + near_plane) / (near_plane - far_plane),
             (2 * far_plane * near_plane) / (near_plane - far_plane)],
            [0, 0, -1, 0],
        ])


def _subtract(a, b):
    return [a[i] - b[i] for i in range(3)]


def _dot(a, b):
    return sum(a[i] * b[i] for i in range(3))


def _cross(a, b):
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def _normalize(vector):
    length = sqrt(_dot(vector, vector))
    if length == 0:
        raise ValueError("нельзя нормировать нулевой вектор")
    return [component / length for component in vector]
