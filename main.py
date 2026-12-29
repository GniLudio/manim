from manim import *


class TestScene(Scene):
    def construct(self) -> None:
        circle = Circle()
        self.add(circle)
        builder = circle.animate()
        self.play(builder, rate_func=smooth)
