from manim import *


class TestScene(Scene):
    def construct(self) -> None:
        mob = Group(Circle(), Square(), Star(), Ellipse()).arrange_in_grid(buff=1)
        self.play(
            AnimationGroup(
                Create(mob),
                Add(mob, self),
                lag_ratio=0.5,
            ),
            run_time=10.0,
            rate_func=linear,
        )
