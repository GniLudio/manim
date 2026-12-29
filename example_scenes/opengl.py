import string
from pathlib import Path

from manim import *
from manim.typing import Point3D

# Copied from https://3b1b.github.io/manim/getting_started/example_scenes.html#surfaceexample.
# Lines that do not yet work with the Community Version are commented.


class TextTest(Scene):
    def construct(self) -> None:
        text = Text(string.ascii_lowercase, stroke_width=4, stroke_color=BLUE).scale(2)
        text2 = (
            Text(string.ascii_uppercase, stroke_width=4, stroke_color=BLUE)
            .scale(2)
            .next_to(text, DOWN)
        )
        self.add(text)
        self.play(Animation())
        self.add(text2)
        self.play(Animation())
        self.interactive_embed()


class InteractiveDevelopment(Scene):
    def construct(self) -> None:
        circle = Circle()
        circle.set_fill(BLUE, opacity=0.5)
        circle.set_stroke(BLUE_E, width=4)
        square = Square()

        self.add(square)
        self.play(Animation())

        # This opens an iPython terminal where you can keep writing
        # lines as if they were part of this construct method.
        # In particular, 'square', 'circle' and 'self' will all be
        # part of the local namespace in that terminal.
        # self.embed()

        # Try copying and pasting some of the lines below into
        # the interactive shell
        self.remove(square)
        self.add(circle)
        self.play(Animation())
        circle.stretch(4, 0)
        self.play(Animation())
        circle.shift(2 * RIGHT).scale(0.25)
        self.play(Animation())

        # text = Text(
        #     """
        #     In general, using the interactive shell
        #     is very helpful when developing new scenes
        # """
        # )
        # self.add(text)
        # self.play(Animation())

        # # In the interactive shell, you can just type
        # # play, add, remove, clear, save_state and restore,
        # # instead of self.play, self.add, self.remove, etc.

        # # To interact with the window, type touch().  You can then
        # # scroll in the window, or zoom by holding down 'z' while scrolling,
        # # and change camera perspective by holding down 'd' while moving
        # # the mouse.  Press 'r' to reset to the standard camera position.
        # # Press 'q' to stop interacting with the window and go back to
        # # typing new commands into the shell.

        # # In principle you can customize a scene to be responsive to
        # # mouse and keyboard interactions
        # circle.always.move_to(self.mouse_point)


class SurfaceExample(ThreeDScene):
    def construct(self) -> None:
        surface_text = Text("For 3d scenes, try using surfaces")
        surface_text.to_edge(UP)
        self.add_fixed_in_frame_mobjects(surface_text)

        def sphere(u: float, v: float, radius: float = 3) -> Point3D:
            return radius * np.array(
                [np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), -np.cos(v)]
            )

        def torus(
            u: float, v: float, major_radius: float, minor_radius: float
        ) -> Point3D:
            return np.array(
                [
                    (major_radius + minor_radius * np.cos(v)) * np.cos(u),
                    (major_radius + minor_radius * np.cos(v)) * np.sin(u),
                    minor_radius * np.sin(v),
                ]
            )

        # The texture is drawn onto the parameter domain: u runs left to right
        # across the image, v from its bottom to its top.
        texture = (
            Path(__file__).resolve().parent
            / "assets"
            / "1280px-Whole_world_-_land_and_oceans.jpg"
        )
        surfaces = [
            Surface(
                func,
                u_range=[0, TAU],
                v_range=v_range,
                resolution=(64, 32),
                texture=texture,
            )
            for func, v_range in [
                (sphere, [0, PI]),
                (lambda u, v: torus(u, v, 1, 1), [0, TAU]),
                (lambda u, v: torus(u, v, 3, 1), [0, TAU]),
            ]
        ]
        for mob in surfaces:
            mob.shift(IN)

        self.set_camera_orientation(phi=70 * DEGREES, theta=-30 * DEGREES)

        surface = surfaces[0]
        wireframe = surface.get_wireframe(color=BLUE, stroke_width=0.5)
        self.add(surface, wireframe)
        self.play(Animation(), run_time=3)
        self.remove(wireframe)

        self.remove(surface)
        self.add(surfaces[1])
        self.play(Animation(), run_time=3)
        self.remove(surfaces[1])

        # Move the camera while the last surface is shown.
        self.begin_ambient_camera_rotation(rate=-0.1)
        self.add(surfaces[2])
        self.play(Animation(), run_time=3)

        # Play around with where the light is.
        light_text = Text("You can move around the light source")
        light_text.move_to(surface_text)
        self.remove(surface_text)
        self.add_fixed_in_frame_mobjects(light_text)
        light = self.light
        light.move_to(3 * IN)
        self.play(Animation(), run_time=5)
        light.shift(10 * OUT)
        self.play(Animation(), run_time=5)
