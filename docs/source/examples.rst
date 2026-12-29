###############
Example Gallery
###############

This gallery contains a collection of best practice code snippets
together with their corresponding video/image output, illustrating
different functionalities all across the library.
These are all under the MIT license, so feel free to copy & paste them to your projects.
Enjoy this taste of Manim!

.. tip::

   This gallery is not the only place in our documentation where you can see explicit
   code and video examples: there are many more in our
   :doc:`reference manual </reference>` -- see, for example, our documentation for
   the modules :mod:`~.tex_mobject`, :mod:`~.geometry`, :mod:`~.moving_camera_scene`,
   and many more.

   Check out our `interactive Jupyter environment <https://mybinder.org/v2/gh/ManimCommunity/jupyter_examples/HEAD?filepath=basic_example_scenes.ipynb>`_
   which allows running the examples online, without requiring a local
   installation.

   Also, visit our `Twitter <https://twitter.com/manim_community/>`_ for more
   *manimations*!



Basic Concepts
==============

.. manim:: ManimCELogo
    :save_last_frame:
    :ref_classes: MathTex Circle Square Triangle

    class ManimCELogo(Scene):
        def construct(self):
            self.camera.background_color = "#ece6e2"
            logo_green = "#87c2a5"
            logo_blue = "#525893"
            logo_red = "#e07a5f"
            logo_black = "#343434"
            ds_m = MathTex(r"\mathbb{M}", fill_color=logo_black).scale(7)
            ds_m.shift(2.25 * LEFT + 1.5 * UP)
            circle = Circle(color=logo_green, fill_opacity=1).shift(LEFT)
            square = Square(color=logo_blue, fill_opacity=1).shift(UP)
            triangle = Triangle(color=logo_red, fill_opacity=1).shift(RIGHT)
            logo = VGroup(triangle, square, circle, ds_m)  # order matters
            logo.move_to(ORIGIN)
            self.add(logo)



.. manim:: BraceAnnotation
    :save_last_frame:
    :ref_classes: Brace
    :ref_methods: Brace.get_text Brace.get_tex

    class BraceAnnotation(Scene):
        def construct(self):
            dot = Dot([-2, -1, 0])
            dot2 = Dot([2, 1, 0])
            line = Line(dot.get_center(), dot2.get_center()).set_color(ORANGE)
            b1 = Brace(line)
            b1text = b1.get_text("Horizontal distance")
            b2 = Brace(line, direction=line.copy().rotate(PI / 2).get_unit_vector())
            b2text = b2.get_tex("x-x_1")
            self.add(line, dot, dot2, b1, b2, b1text, b2text)

.. manim:: VectorArrow
    :save_last_frame:
    :ref_classes: Dot Arrow NumberPlane Text

    class VectorArrow(Scene):
        def construct(self):
            dot = Dot(ORIGIN)
            arrow = Arrow(ORIGIN, [2, 2, 0], buff=0)
            numberplane = NumberPlane()
            origin_text = Text('(0, 0)').next_to(dot, DOWN)
            tip_text = Text('(2, 2)').next_to(arrow.get_end(), RIGHT)
            self.add(numberplane, dot, arrow, origin_text, tip_text)

.. manim:: GradientImageFromArray
    :save_last_frame:
    :ref_classes: ImageMobject

    class GradientImageFromArray(Scene):
        def construct(self):
            n = 256
            imageArray = np.uint8(
                [[i * 256 / n for i in range(0, n)] for _ in range(0, n)]
            )
            image = ImageMobject(imageArray).scale(2)
            image.background_rectangle = SurroundingRectangle(image, color=GREEN)
            self.add(image, image.background_rectangle)

.. manim:: BooleanOperations
    :save_last_frame:
    :ref_classes: Union Intersection Exclusion Difference

    class BooleanOperations(Scene):
        def construct(self):
            ellipse1 = Ellipse(
                width=4.0, height=5.0, fill_opacity=0.5, color=BLUE, stroke_width=10
            ).move_to(LEFT)
            ellipse2 = ellipse1.copy().set_color(color=RED).move_to(RIGHT)
            bool_ops_text = MarkupText("<u>Boolean Operation</u>").next_to(ellipse1, UP * 3)
            ellipse_group = Group(bool_ops_text, ellipse1, ellipse2).move_to(LEFT * 3)
            self.add(ellipse_group)

            i = Intersection(ellipse1, ellipse2, color=GREEN, fill_opacity=0.5)
            i.scale(0.25).move_to(RIGHT * 5 + UP * 2.5)
            self.add(i)
            intersection_text = Text("Intersection", font_size=23).next_to(i, UP)
            self.add(intersection_text)

            u = Union(ellipse1, ellipse2, color=ORANGE, fill_opacity=0.5)
            union_text = Text("Union", font_size=23)
            u.scale(0.3).next_to(i, DOWN, buff=union_text.height * 3)
            self.add(u)
            union_text.next_to(u, UP)
            self.add(union_text)

            e = Exclusion(ellipse1, ellipse2, color=YELLOW, fill_opacity=0.5)
            exclusion_text = Text("Exclusion", font_size=23)
            e.scale(0.3).next_to(u, DOWN, buff=exclusion_text.height * 3.5)
            self.add(e)
            exclusion_text.next_to(e, UP)
            self.add(exclusion_text)

            d = Difference(ellipse1, ellipse2, color=PINK, fill_opacity=0.5)
            difference_text = Text("Difference", font_size=23)
            d.scale(0.3).next_to(u, LEFT, buff=difference_text.height * 3.5)
            self.add(d)
            difference_text.next_to(d, UP)
            self.add(difference_text)


Animations
==========

.. manim:: MovingAround
    :save_last_frame:
    :ref_methods: Mobject.shift VMobject.set_fill Mobject.scale Mobject.rotate

    class MovingAround(Scene):
        def construct(self):
            square = Square(color=BLUE, fill_opacity=1)

            square.shift(LEFT)
            square.set_fill(ORANGE)
            square.scale(0.3)
            square.rotate(0.4)

.. manim:: MovingAngle
    :ref_classes: Angle
    :ref_methods: Mobject.rotate

    class MovingAngle(Scene):
        def construct(self):
            rotation_center = LEFT

            theta_tracker = ValueTracker(110)
            line1 = Line(LEFT, RIGHT)
            line_moving = Line(LEFT, RIGHT)
            line_ref = line_moving.copy()
            line_moving.rotate(
                theta_tracker.get_value() * DEGREES, about_point=rotation_center
            )
            a = Angle(line1, line_moving, radius=0.5, other_angle=False)
            tex = MathTex(r"\theta").move_to(
                Angle(
                    line1, line_moving, radius=0.5 + 3 * SMALL_BUFF, other_angle=False
                ).point_from_proportion(0.5)
            )

            self.add(line1, line_moving, a, tex)
            self.play(Animation())

            line_moving.add_updater(
                lambda x: x.become(line_ref.copy()).rotate(
                    theta_tracker.get_value() * DEGREES, about_point=rotation_center
                )
            )

            a.add_updater(
                lambda x: x.become(Angle(line1, line_moving, radius=0.5, other_angle=False))
            )
            tex.add_updater(
                lambda x: x.move_to(
                    Angle(
                        line1, line_moving, radius=0.5 + 3 * SMALL_BUFF, other_angle=False
                    ).point_from_proportion(0.5)
                )
            )

            theta_tracker.set_value(40)
            theta_tracker.increment_value(140)
            tex.set_color(RED)
            theta_tracker.set_value(350)

.. tip::

   You can use multiple ValueTrackers simultaneously.

.. manim:: MovingDots

    class MovingDots(Scene):
        def construct(self):
            d1,d2=Dot(color=BLUE),Dot(color=GREEN)
            dg=VGroup(d1,d2).arrange(RIGHT,buff=1)
            l1=Line(d1.get_center(),d2.get_center()).set_color(RED)
            x=ValueTracker(0)
            y=ValueTracker(0)
            d1.add_updater(lambda z: z.set_x(x.get_value()))
            d2.add_updater(lambda z: z.set_y(y.get_value()))
            l1.add_updater(lambda z: z.match_points(Line(d1.get_center(),d2.get_center())))
            self.add(d1,d2,l1)
            x.set_value(5)
            y.set_value(4)
            self.play(Animation())

.. manim:: MovingGroupToDestination
    :save_last_frame:

    class MovingGroupToDestination(Scene):
        def construct(self):
            group = VGroup(Dot(LEFT), Dot(ORIGIN), Dot(RIGHT, color=RED), Dot(2 * RIGHT)).scale(1.4)
            dest = Dot([4, 3, 0], color=YELLOW)
            self.add(group, dest)
            group.shift(dest.get_center() - group[2].get_center())

.. manim:: RotationUpdater
    :ref_methods: Mobject.add_updater Mobject.remove_updater

    class RotationUpdater(Scene):
        def construct(self):
            def updater_forth(mobj, dt):
                mobj.rotate_about_origin(dt)
            def updater_back(mobj, dt):
                mobj.rotate_about_origin(-dt)
            line_reference = Line(ORIGIN, LEFT).set_color(WHITE)
            line_moving = Line(ORIGIN, LEFT).set_color(YELLOW)
            line_moving.add_updater(updater_forth)
            self.add(line_reference, line_moving)
            self.play(Animation(), run_time=2)
            line_moving.remove_updater(updater_forth)
            line_moving.add_updater(updater_back)
            self.play(Animation(), run_time=2)
            line_moving.remove_updater(updater_back)
            self.play(Animation(), run_time=0.5)

Plotting with Manim
===================

.. manim:: SinAndCosFunctionPlot
    :save_last_frame:
    :ref_modules: manim.mobject.coordinate_systems
    :ref_classes: MathTex
    :ref_methods: Axes.plot Axes.get_vertical_line_to_graph Axes.input_to_graph_point Axes.get_axis_labels

    class SinAndCosFunctionPlot(Scene):
        def construct(self):
            axes = Axes(
                x_range=[-10, 10.3, 1],
                y_range=[-1.5, 1.5, 1],
                x_length=10,
                axis_config={"color": GREEN},
                x_axis_config={
                    "numbers_to_include": np.arange(-10, 10.01, 2),
                    "numbers_with_elongated_ticks": np.arange(-10, 10.01, 2),
                },
                tips=False,
            )
            axes_labels = axes.get_axis_labels()
            sin_graph = axes.plot(lambda x: np.sin(x), color=BLUE)
            cos_graph = axes.plot(lambda x: np.cos(x), color=RED)

            sin_label = axes.get_graph_label(
                sin_graph, "\\sin(x)", x_val=-10, direction=UP / 2
            )
            cos_label = axes.get_graph_label(cos_graph, label="\\cos(x)")

            vert_line = axes.get_vertical_line(
                axes.i2gp(TAU, cos_graph), color=YELLOW, line_func=Line
            )
            line_label = axes.get_graph_label(
                cos_graph, r"x=2\pi", x_val=TAU, direction=UR, color=WHITE
            )

            plot = VGroup(axes, sin_graph, cos_graph, vert_line)
            labels = VGroup(axes_labels, sin_label, cos_label, line_label)
            self.add(plot, labels)



.. manim:: ArgMinExample

   class ArgMinExample(Scene):
       def construct(self):
           ax = Axes(
               x_range=[0, 10], y_range=[0, 100, 10], axis_config={"include_tip": False}
           )
           labels = ax.get_axis_labels(x_label="x", y_label="f(x)")

           t = ValueTracker(0)

           def func(x):
               return 2 * (x - 5) ** 2
           graph = ax.plot(func, color=MAROON)

           initial_point = [ax.coords_to_point(t.get_value(), func(t.get_value()))]
           dot = Dot(point=initial_point)

           dot.add_updater(lambda x: x.move_to(ax.c2p(t.get_value(), func(t.get_value()))))
           x_space = np.linspace(*ax.x_range[:2],200)
           minimum_index = func(x_space).argmin()

           self.add(ax, labels, graph, dot)
           t.set_value(x_space[minimum_index])
           self.play(Animation())

.. manim:: GraphAreaPlot
    :save_last_frame:
    :ref_modules: manim.mobject.coordinate_systems
    :ref_methods: Axes.plot Axes.get_vertical_line_to_graph Axes.get_area Axes.get_axis_labels

    class GraphAreaPlot(Scene):
        def construct(self):
            ax = Axes(
                x_range=[0, 5],
                y_range=[0, 6],
                x_axis_config={"numbers_to_include": [2, 3]},
                tips=False,
            )

            labels = ax.get_axis_labels()

            curve_1 = ax.plot(lambda x: 4 * x - x ** 2, x_range=[0, 4], color=BLUE_C)
            curve_2 = ax.plot(
                lambda x: 0.8 * x ** 2 - 3 * x + 4,
                x_range=[0, 4],
                color=GREEN_B,
            )

            line_1 = ax.get_vertical_line(ax.input_to_graph_point(2, curve_1), color=YELLOW)
            line_2 = ax.get_vertical_line(ax.i2gp(3, curve_1), color=YELLOW)

            riemann_area = ax.get_riemann_rectangles(curve_1, x_range=[0.3, 0.6], dx=0.03, color=BLUE, fill_opacity=0.5)
            area = ax.get_area(curve_2, [2, 3], bounded_graph=curve_1, color=GREY, opacity=0.5)

            self.add(ax, labels, curve_1, curve_2, line_1, line_2, riemann_area, area)

.. manim:: HeatDiagramPlot
    :save_last_frame:
    :ref_modules: manim.mobject.coordinate_systems
    :ref_methods: Axes.plot_line_graph Axes.get_axis_labels

    class HeatDiagramPlot(Scene):
        def construct(self):
            ax = Axes(
                x_range=[0, 40, 5],
                y_range=[-8, 32, 5],
                x_length=9,
                y_length=6,
                x_axis_config={"numbers_to_include": np.arange(0, 40, 5)},
                y_axis_config={"numbers_to_include": np.arange(-5, 34, 5)},
                tips=False,
            )
            labels = ax.get_axis_labels(
                x_label=Tex(r"$\Delta Q$"), y_label=Tex(r"T[$^\circ C$]")
            )

            x_vals = [0, 8, 38, 39]
            y_vals = [20, 0, 0, -5]
            graph = ax.plot_line_graph(x_values=x_vals, y_values=y_vals)

            self.add(ax, labels, graph)


Special Camera Settings
=======================

.. manim:: FixedInFrameMObjectTest
    :save_last_frame:
    :ref_classes: ThreeDScene
    :ref_methods: ThreeDScene.set_camera_orientation ThreeDScene.add_fixed_in_frame_mobjects

    class FixedInFrameMObjectTest(ThreeDScene):
        def construct(self):
            axes = ThreeDAxes()
            self.set_camera_orientation(phi=75 * DEGREES, theta=-45 * DEGREES)
            text3d = Text("This is a 3D text")
            self.add_fixed_in_frame_mobjects(text3d)
            text3d.to_corner(UL)
            self.add(axes)

.. manim:: ThreeDLightSourcePosition
    :save_last_frame:
    :ref_classes: ThreeDScene ThreeDAxes Surface
    :ref_methods: ThreeDScene.set_camera_orientation

    class ThreeDLightSourcePosition(ThreeDScene):
        def construct(self):
            axes = ThreeDAxes()
            sphere = Surface(
                lambda u, v: np.array([
                    1.5 * np.cos(u) * np.cos(v),
                    1.5 * np.cos(u) * np.sin(v),
                    1.5 * np.sin(u)
                ]), v_range=[0, TAU], u_range=[-PI / 2, PI / 2],
                resolution=(15, 32)
            ).set_fill_by_checkerboard(RED_D, RED_E)
            self.light.move_to(3*IN)
            self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)
            self.add(axes, sphere)


.. manim:: ThreeDCameraRotation
    :ref_classes: ThreeDScene ThreeDAxes
    :ref_methods: ThreeDScene.begin_ambient_camera_rotation ThreeDScene.stop_ambient_camera_rotation

    class ThreeDCameraRotation(ThreeDScene):
        def construct(self):
            axes = ThreeDAxes()
            circle=Circle()
            self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)
            self.add(circle,axes)
            self.begin_ambient_camera_rotation(rate=0.1)
            self.play(Animation())
            self.stop_ambient_camera_rotation()
            self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)
            self.play(Animation())

.. manim:: ThreeDCameraIllusionRotation
    :ref_classes: ThreeDScene ThreeDAxes
    :ref_methods: ThreeDScene.begin_3dillusion_camera_rotation ThreeDScene.stop_3dillusion_camera_rotation

    class ThreeDCameraIllusionRotation(ThreeDScene):
        def construct(self):
            axes = ThreeDAxes()
            circle=Circle()
            self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)
            self.add(circle,axes)
            self.begin_3dillusion_camera_rotation(rate=2)
            self.play(Animation(), run_time=PI/2)
            self.stop_3dillusion_camera_rotation()

.. manim:: ThreeDSurfacePlot
   :save_last_frame:
   :ref_classes: ThreeDScene Surface
   :renderer: opengl

   class ThreeDSurfacePlot(ThreeDScene):
       def construct(self):
           resolution_fa = 24
           self.set_camera_orientation(phi=75 * DEGREES, theta=-30 * DEGREES)

           def param_gauss(u, v):
               x = u
               y = v
               sigma, mu = 0.4, [0.0, 0.0]
               d = np.linalg.norm(np.array([x - mu[0], y - mu[1]]))
               z = np.exp(-(d ** 2 / (2.0 * sigma ** 2)))
               return np.array([x, y, z])

           gauss_plane = Surface(
               param_gauss,
               resolution=(resolution_fa, resolution_fa),
               v_range=[-2, +2],
               u_range=[-2, +2]
           )

           gauss_plane.scale(2, about_point=ORIGIN)
           gauss_plane.set_style(fill_opacity=1,stroke_color=GREEN)
           gauss_plane.set_fill_by_checkerboard(ORANGE, BLUE, opacity=0.5)
           axes = ThreeDAxes()
           self.add(axes,gauss_plane)
