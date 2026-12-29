from manim import *


class TestScene(Scene):
    def construct(self) -> None:
        mob = Group(Circle(), Square(), Star(), Ellipse()).arrange_in_grid(buff=1)
        self.add(mob)
        self.play(
            AnimationGroup(
                Create(mob),
                Reverse(Create(mob)),
                lag_ratio=1.5,
            ),
            run_time=10.0,
            rate_func=linear,
        )
