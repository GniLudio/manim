from manim import *


class TestScene(Scene):
    def construct(self) -> None:
        circle = Circle()
        self.play(
            AnimationGroup(
                Add(circle, self),
                circle.animate().scale(3),
                durations=[0, 1],
            ),
            run_time=1,
            rate_func=linear,
        )
        self.play(Wait())
