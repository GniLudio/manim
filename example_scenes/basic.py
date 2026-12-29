#!/usr/bin/env python


from manim import *

# To watch one of these scenes, run the following:
# python --quality m manim -p example_scenes.py SquareToCircle
#
# Use the flag --quality l for a faster rendering at a lower quality.
# Use -s to skip to the end and just save the final frame
# Use the -p to have preview of the animation (or image, if -s was
# used) pop up once done.
# Use -n <number> to skip ahead to the nth animation of a scene.
# Use -r <number> to specify a resolution (for example, -r 1920,1080
# for a 1920x1080 video)
#
# Animation is a placeholder: it holds the scene for a while without changing it.


class OpeningManim(Scene):
    def construct(self):
        title = Tex(r"This is some \LaTeX")
        basel = MathTex(r"\sum_{n=1}^\infty \frac{1}{n^2} = \frac{\pi^2}{6}")
        VGroup(title, basel).arrange(DOWN)
        self.add(title, basel)
        self.play(Animation())

        transform_title = Tex("That was a transform")
        transform_title.to_corner(UP + LEFT)
        self.remove(title, basel)
        self.add(transform_title)
        self.play(Animation())
        self.remove(transform_title)

        grid = NumberPlane()
        grid_title = Tex("This is a grid", font_size=72)
        grid_title.move_to(transform_title)
        self.add(grid, grid_title)  # Make sure title is on top of grid
        self.play(Animation(), run_time=3)

        grid.prepare_for_nonlinear_transform()
        warped_grid = grid.copy().apply_function(
            lambda p: p + np.array([np.sin(p[1]), np.sin(p[0]), 0])
        )
        self.remove(grid)
        self.add(warped_grid, grid_title)
        self.play(Animation(), run_time=3)

        grid_transform_title = Tex(
            r"That was a non-linear function \\ applied to the grid",
        )
        grid_transform_title.move_to(grid_title, UL)
        self.remove(grid_title)
        self.add(grid_transform_title)
        self.play(Animation())


class SquareToCircle(Scene):
    def construct(self):
        circle = Circle()
        square = Square()
        square.flip(RIGHT)
        square.rotate(-3 * TAU / 8)
        circle.set_fill(PINK, opacity=0.5)

        self.add(square)
        self.play(Animation())
        self.remove(square)

        self.add(circle)
        self.play(Animation())


class WarpSquare(Scene):
    def construct(self):
        square = Square()
        warped = square.copy().apply_function(
            lambda point: complex_to_R3(np.exp(R3_to_complex(point)))
        )
        self.add(square)
        self.play(Animation())
        self.remove(square)

        self.add(warped)
        self.play(Animation())


class WriteStuff(Scene):
    def construct(self):
        example_text = Tex("This is a some text", tex_to_color_map={"text": YELLOW})
        example_tex = MathTex(
            "\\sum_{k=1}^\\infty {1 \\over k^2} = {\\pi^2 \\over 6}",
        )
        group = VGroup(example_text, example_tex)
        group.arrange(DOWN)
        group.width = config["frame_width"] - 2 * LARGE_BUFF

        self.add(example_text)
        self.play(Animation())
        self.add(example_tex)
        self.play(Animation())


class UpdatersExample(Scene):
    def construct(self):
        decimal = DecimalNumber(
            0,
            show_ellipsis=True,
            num_decimal_places=3,
            include_sign=True,
        )
        square = Square().to_edge(UP)

        decimal.add_updater(lambda d: d.next_to(square, RIGHT))
        decimal.add_updater(lambda d: d.set_value(square.get_center()[1]))
        self.add(square, decimal)
        self.play(Animation())
        square.to_edge(DOWN)  # The updaters make the number follow.
        self.play(Animation())


Triangle.set_default(stroke_width=20)


class LineJoints(Scene):
    def construct(self):
        t1 = Triangle()
        t2 = Triangle(joint_type=LineJointType.ROUND)
        t3 = Triangle(joint_type=LineJointType.BEVEL)

        grp = VGroup(t1, t2, t3).arrange(RIGHT)
        grp.set(width=config.frame_width - 1)

        self.add(grp)


# See many more examples at https://docs.manim.community/en/stable/examples.html
