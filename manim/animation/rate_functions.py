"""Animations that play another animation with a rate function.

There is one for each of the :mod:`~.rate_functions`, with the same name in camel case:
:class:`EaseOutBounce` applies :func:`.ease_out_bounce`. They give the animations of one
play different rate functions, and can be nested.

.. note::

    The ``rate_func`` of :meth:`.Scene.play` is applied first, and it is
    :func:`.smooth` by default. Pass ``rate_func=linear`` to see only the rate functions
    of the animations.

Examples
--------

.. manim:: RateFunctionAnimations

    class RateFunctionAnimations(Scene):
        def construct(self):
            dots = VGroup(*[Dot(color=c) for c in (RED, GREEN, BLUE)])
            dots.arrange(DOWN, buff=1).shift(3 * LEFT)
            self.add(dots)
            self.play(
                Linear(dots[0].animate().shift(6 * RIGHT)),
                EaseOutBounce(dots[1].animate().shift(6 * RIGHT)),
                ThereAndBack(dots[2].animate().shift(6 * RIGHT)),
                run_time=3,
                rate_func=linear,
            )
"""

from manim.animation.animation_like import AnimationLike
from manim.animation.composition import AnimationGroup
from manim.utils.rate_functions import (
    RateFunction,
    double_smooth,
    ease_in_back,
    ease_in_bounce,
    ease_in_circ,
    ease_in_cubic,
    ease_in_elastic,
    ease_in_expo,
    ease_in_out_back,
    ease_in_out_bounce,
    ease_in_out_circ,
    ease_in_out_cubic,
    ease_in_out_elastic,
    ease_in_out_expo,
    ease_in_out_quad,
    ease_in_out_quart,
    ease_in_out_quint,
    ease_in_out_sine,
    ease_in_quad,
    ease_in_quart,
    ease_in_quint,
    ease_in_sine,
    ease_out_back,
    ease_out_bounce,
    ease_out_circ,
    ease_out_cubic,
    ease_out_elastic,
    ease_out_expo,
    ease_out_quad,
    ease_out_quart,
    ease_out_quint,
    ease_out_sine,
    exponential_decay,
    linear,
    lingering,
    not_quite_there,
    reverse,
    running_start,
    rush_from,
    rush_into,
    slow_into,
    smooth,
    smoothererstep,
    smootherstep,
    smoothstep,
    squish_rate_func,
    there_and_back,
    there_and_back_with_pause,
    wiggle,
)

__all__ = [
    "ApplyRateFunction",
    "Linear",
    "Reverse",
    "Smooth",
    "Smoothstep",
    "Smootherstep",
    "Smoothererstep",
    "RushInto",
    "RushFrom",
    "SlowInto",
    "DoubleSmooth",
    "ThereAndBack",
    "ThereAndBackWithPause",
    "RunningStart",
    "NotQuiteThere",
    "Wiggle",
    "SquishRateFunc",
    "Lingering",
    "ExponentialDecay",
    "EaseInSine",
    "EaseOutSine",
    "EaseInOutSine",
    "EaseInQuad",
    "EaseOutQuad",
    "EaseInOutQuad",
    "EaseInCubic",
    "EaseOutCubic",
    "EaseInOutCubic",
    "EaseInQuart",
    "EaseOutQuart",
    "EaseInOutQuart",
    "EaseInQuint",
    "EaseOutQuint",
    "EaseInOutQuint",
    "EaseInExpo",
    "EaseOutExpo",
    "EaseInOutExpo",
    "EaseInCirc",
    "EaseOutCirc",
    "EaseInOutCirc",
    "EaseInBack",
    "EaseOutBack",
    "EaseInOutBack",
    "EaseInElastic",
    "EaseOutElastic",
    "EaseInOutElastic",
    "EaseInBounce",
    "EaseOutBounce",
    "EaseInOutBounce",
]


class ApplyRateFunction(AnimationGroup):
    def __init__(self, animation: AnimationLike, rate_function: RateFunction) -> None:
        super().__init__(animation)
        self.rate_function = rate_function

    def interpolate(self, alpha: float) -> None:
        return super().interpolate(self.rate_function(alpha))


class Linear(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, linear)


class Reverse(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, reverse)


class Smooth(ApplyRateFunction):
    def __init__(self, animation: AnimationLike, *, inflection: float = 10.0) -> None:
        super().__init__(animation, lambda t: smooth(t, inflection))


class Smoothstep(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, smoothstep)


class Smootherstep(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, smootherstep)


class Smoothererstep(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, smoothererstep)


class RushInto(ApplyRateFunction):
    def __init__(self, animation: AnimationLike, *, inflection: float = 10.0) -> None:
        super().__init__(animation, lambda t: rush_into(t, inflection))


class RushFrom(ApplyRateFunction):
    def __init__(self, animation: AnimationLike, *, inflection: float = 10.0) -> None:
        super().__init__(animation, lambda t: rush_from(t, inflection))


class SlowInto(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, slow_into)


class DoubleSmooth(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, double_smooth)


class ThereAndBack(ApplyRateFunction):
    def __init__(self, animation: AnimationLike, *, inflection: float = 10.0) -> None:
        super().__init__(animation, lambda t: there_and_back(t, inflection))


class ThereAndBackWithPause(ApplyRateFunction):
    def __init__(
        self, animation: AnimationLike, *, pause_ratio: float = 1.0 / 3
    ) -> None:
        super().__init__(animation, lambda t: there_and_back_with_pause(t, pause_ratio))


class RunningStart(ApplyRateFunction):
    def __init__(self, animation: AnimationLike, *, pull_factor: float = -0.5) -> None:
        super().__init__(animation, lambda t: running_start(t, pull_factor))


class NotQuiteThere(ApplyRateFunction):
    def __init__(
        self,
        animation: AnimationLike,
        func: RateFunction = smooth,
        *,
        proportion: float = 0.7,
    ) -> None:
        super().__init__(animation, not_quite_there(func, proportion))


class Wiggle(ApplyRateFunction):
    def __init__(self, animation: AnimationLike, *, wiggles: float = 2) -> None:
        super().__init__(animation, lambda t: wiggle(t, wiggles))


class SquishRateFunc(ApplyRateFunction):
    def __init__(
        self,
        animation: AnimationLike,
        func: RateFunction,
        *,
        a: float = 0.4,
        b: float = 0.6,
    ) -> None:
        super().__init__(animation, squish_rate_func(func, a, b))


class Lingering(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, lingering)


class ExponentialDecay(ApplyRateFunction):
    def __init__(self, animation: AnimationLike, *, half_life: float = 0.1) -> None:
        super().__init__(animation, lambda t: exponential_decay(t, half_life))


class EaseInSine(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_sine)


class EaseOutSine(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_out_sine)


class EaseInOutSine(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_out_sine)


class EaseInQuad(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_quad)


class EaseOutQuad(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_out_quad)


class EaseInOutQuad(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_out_quad)


class EaseInCubic(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_cubic)


class EaseOutCubic(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_out_cubic)


class EaseInOutCubic(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_out_cubic)


class EaseInQuart(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_quart)


class EaseOutQuart(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_out_quart)


class EaseInOutQuart(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_out_quart)


class EaseInQuint(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_quint)


class EaseOutQuint(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_out_quint)


class EaseInOutQuint(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_out_quint)


class EaseInExpo(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_expo)


class EaseOutExpo(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_out_expo)


class EaseInOutExpo(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_out_expo)


class EaseInCirc(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_circ)


class EaseOutCirc(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_out_circ)


class EaseInOutCirc(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_out_circ)


class EaseInBack(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_back)


class EaseOutBack(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_out_back)


class EaseInOutBack(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_out_back)


class EaseInElastic(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_elastic)


class EaseOutElastic(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_out_elastic)


class EaseInOutElastic(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_out_elastic)


class EaseInBounce(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_bounce)


class EaseOutBounce(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_out_bounce)


class EaseInOutBounce(ApplyRateFunction):
    def __init__(self, animation: AnimationLike) -> None:
        super().__init__(animation, ease_in_out_bounce)
