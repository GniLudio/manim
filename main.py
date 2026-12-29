from manim import *


class TestScene(Scene):
    def construct(self) -> None:
        group = Group(Circle(), Square(), Star(), Ellipse()).arrange_in_grid()
        self.add(group)
        self.play(
            AnimationGroup(
                Create(group),
                Reverse(Create(group)),
                lag_ratio=1.0,
            ),
            run_time=10.0,
            rate_func=linear,
        )
