
from mesh import create_cube
from animation import render_animation


def main():
    cube_mesh = create_cube()
    print(f"Tops: {len(cube_mesh.vertices)}")
    print(f"Triangles: {len(cube_mesh.triangles)}")
    render_animation(cube_mesh)


if __name__ == "__main__":
    main()
