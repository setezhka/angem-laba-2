
from pathlib import Path
from time import perf_counter

from matrix import Matrix4
from camera import create_view_matrix, create_projection_matrix
from renderer import render_wireframe


IMAGE_WIDTH = 640
IMAGE_HEIGHT = 480
FRAME_COUNT = 120
ROTATION_SPEED_DEGREES = 3.0
FRAME_DURATION_MS = 40

OUTPUT_DIRECTORY = Path("frames")
GIF_FILENAME = "rotating_cube.gif"


def render_animation(mesh):
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)

    view_matrix = create_view_matrix()
    projection_matrix = create_projection_matrix(IMAGE_WIDTH, IMAGE_HEIGHT)
    projection_view_matrix = projection_matrix.multiply(view_matrix)

    saved_frames = []
    total_start = perf_counter()

    for frame_number in range(FRAME_COUNT):
        rotation_angle = frame_number * ROTATION_SPEED_DEGREES
        model_matrix = Matrix4.rotation_y(rotation_angle)

        #для столбцов-векторов MVP = P * V * M:
        # сначала применяется M, затем V, затем P.
        mvp_matrix = projection_view_matrix.multiply(model_matrix)

        frame_image = render_wireframe(mesh, mvp_matrix, IMAGE_WIDTH, IMAGE_HEIGHT)

        frame_path = OUTPUT_DIRECTORY / f"frame_{frame_number:04d}.png"
        frame_image.save(frame_path)
        saved_frames.append(frame_image)

    elapsed = perf_counter() - total_start

    gif_path = OUTPUT_DIRECTORY / GIF_FILENAME
    saved_frames[0].save(
        gif_path,
        save_all=True,
        append_images=saved_frames[1:],
        duration=FRAME_DURATION_MS,
        loop=0,
        optimize=False,
    )

    average_frame_time = elapsed / FRAME_COUNT
    print(f"frames: {FRAME_COUNT}")
    print(f"triangles in mesh: {len(mesh.triangles)}")
    print(f"size: {IMAGE_WIDTH}x{IMAGE_HEIGHT}")
    print(f"time of render frame: {average_frame_time:.4f} s")
    print(f"GIF: {gif_path.resolve()}")
    print(f"frames in: {OUTPUT_DIRECTORY.resolve()}")
