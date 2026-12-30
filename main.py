from manim import *


class TestScene(Scene):
    def construct(self) -> None:
        circle = Circle()
        self.add(circle)
        self.play(
            AnimationGroup(
                circle.animate().shift(3 * RIGHT),
                circle.animate().shift(3 * UP),
                lag_ratio=1.0,
            ),
            run_time=3.0,
            rate_func=linear,
        )
