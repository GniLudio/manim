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

from collections.abc import Callable
from typing import Any, TypeAlias

from manim.animation.animation import Animation
from manim.animation.composition import AnimationGroup
from manim.mobject.mobject import AnimationBuilder, Mobject
from manim.utils import rate_functions
from manim.utils.rate_functions import RateFunction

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

_AnimationLike: TypeAlias = Animation | AnimationBuilder[Any] | Mobject[Any]


class ApplyRateFunction(AnimationGroup):
    """Play an animation with a rate function.

    Parameters
    ----------
    animation
        The animation to play, or the builder returned by ``mobject.animate()``.
    rate_function
        The progress of ``animation`` as a function of the progress of this one. It may
        go below 0 and above 1, as :func:`.ease_out_back` does.
    """

    def __init__(
        self,
        animation: _AnimationLike,
        rate_function: Callable[[float], float],
        *,
        lag_ratio: float = 0,
    ) -> None:
        super().__init__(animation, lag_ratio=lag_ratio)
        self.rate_function = rate_function

    def interpolate(self, alpha: float) -> None:
        # Not through the group, which would cut off what is below 0 or above 1.
        alpha = self.rate_function(alpha)
        for animation in self.animations:
            animation.interpolate(alpha)


# Parameters are bound with lambdas, not with functools.partial: the cache key of a play
# includes the closure of a function, but not the arguments of a partial.


class Linear(ApplyRateFunction):
    """Play an animation with the rate function :func:`.linear`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.linear)


class Reverse(ApplyRateFunction):
    """Play an animation with the rate function :func:`.reverse`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.reverse)


class Smooth(ApplyRateFunction):
    """Play an animation with the rate function :func:`.smooth`."""

    def __init__(
        self,
        animation: _AnimationLike,
        *,
        inflection: float = 10.0,
    ) -> None:
        super().__init__(animation, lambda t: rate_functions.smooth(t, inflection))


class Smoothstep(ApplyRateFunction):
    """Play an animation with the rate function :func:`.smoothstep`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.smoothstep)


class Smootherstep(ApplyRateFunction):
    """Play an animation with the rate function :func:`.smootherstep`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.smootherstep)


class Smoothererstep(ApplyRateFunction):
    """Play an animation with the rate function :func:`.smoothererstep`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.smoothererstep)


class RushInto(ApplyRateFunction):
    """Play an animation with the rate function :func:`.rush_into`."""

    def __init__(
        self,
        animation: _AnimationLike,
        *,
        inflection: float = 10.0,
    ) -> None:
        super().__init__(animation, lambda t: rate_functions.rush_into(t, inflection))


class RushFrom(ApplyRateFunction):
    """Play an animation with the rate function :func:`.rush_from`."""

    def __init__(
        self,
        animation: _AnimationLike,
        *,
        inflection: float = 10.0,
    ) -> None:
        super().__init__(animation, lambda t: rate_functions.rush_from(t, inflection))


class SlowInto(ApplyRateFunction):
    """Play an animation with the rate function :func:`.slow_into`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.slow_into)


class DoubleSmooth(ApplyRateFunction):
    """Play an animation with the rate function :func:`.double_smooth`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.double_smooth)


class ThereAndBack(ApplyRateFunction):
    """Play an animation with the rate function :func:`.there_and_back`."""

    def __init__(
        self,
        animation: _AnimationLike,
        *,
        inflection: float = 10.0,
    ) -> None:
        super().__init__(
            animation, lambda t: rate_functions.there_and_back(t, inflection)
        )


class ThereAndBackWithPause(ApplyRateFunction):
    """Play an animation with the rate function :func:`.there_and_back_with_pause`."""

    def __init__(
        self,
        animation: _AnimationLike,
        *,
        pause_ratio: float = 1.0 / 3,
    ) -> None:
        super().__init__(
            animation,
            lambda t: rate_functions.there_and_back_with_pause(t, pause_ratio),
        )


class RunningStart(ApplyRateFunction):
    """Play an animation with the rate function :func:`.running_start`."""

    def __init__(
        self,
        animation: _AnimationLike,
        *,
        pull_factor: float = -0.5,
    ) -> None:
        super().__init__(
            animation, lambda t: rate_functions.running_start(t, pull_factor)
        )


class NotQuiteThere(ApplyRateFunction):
    """Play an animation with the rate function :func:`.not_quite_there`."""

    def __init__(
        self,
        animation: _AnimationLike,
        func: RateFunction = rate_functions.smooth,
        *,
        proportion: float = 0.7,
    ) -> None:
        super().__init__(animation, rate_functions.not_quite_there(func, proportion))


class Wiggle(ApplyRateFunction):
    """Play an animation with the rate function :func:`.wiggle`."""

    def __init__(
        self,
        animation: _AnimationLike,
        *,
        wiggles: float = 2,
    ) -> None:
        super().__init__(animation, lambda t: rate_functions.wiggle(t, wiggles))


class SquishRateFunc(ApplyRateFunction):
    """Play an animation with the rate function :func:`.squish_rate_func`."""

    def __init__(
        self,
        animation: _AnimationLike,
        func: RateFunction,
        *,
        a: float = 0.4,
        b: float = 0.6,
    ) -> None:
        super().__init__(animation, rate_functions.squish_rate_func(func, a, b))


class Lingering(ApplyRateFunction):
    """Play an animation with the rate function :func:`.lingering`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.lingering)


class ExponentialDecay(ApplyRateFunction):
    """Play an animation with the rate function :func:`.exponential_decay`."""

    def __init__(
        self,
        animation: _AnimationLike,
        *,
        half_life: float = 0.1,
    ) -> None:
        super().__init__(
            animation, lambda t: rate_functions.exponential_decay(t, half_life)
        )


class EaseInSine(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_sine`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_sine)


class EaseOutSine(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_out_sine`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_out_sine)


class EaseInOutSine(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_out_sine`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_out_sine)


class EaseInQuad(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_quad`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_quad)


class EaseOutQuad(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_out_quad`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_out_quad)


class EaseInOutQuad(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_out_quad`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_out_quad)


class EaseInCubic(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_cubic`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_cubic)


class EaseOutCubic(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_out_cubic`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_out_cubic)


class EaseInOutCubic(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_out_cubic`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_out_cubic)


class EaseInQuart(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_quart`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_quart)


class EaseOutQuart(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_out_quart`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_out_quart)


class EaseInOutQuart(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_out_quart`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_out_quart)


class EaseInQuint(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_quint`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_quint)


class EaseOutQuint(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_out_quint`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_out_quint)


class EaseInOutQuint(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_out_quint`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_out_quint)


class EaseInExpo(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_expo`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_expo)


class EaseOutExpo(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_out_expo`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_out_expo)


class EaseInOutExpo(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_out_expo`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_out_expo)


class EaseInCirc(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_circ`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_circ)


class EaseOutCirc(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_out_circ`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_out_circ)


class EaseInOutCirc(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_out_circ`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_out_circ)


class EaseInBack(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_back`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_back)


class EaseOutBack(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_out_back`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_out_back)


class EaseInOutBack(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_out_back`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_out_back)


class EaseInElastic(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_elastic`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_elastic)


class EaseOutElastic(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_out_elastic`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_out_elastic)


class EaseInOutElastic(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_out_elastic`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_out_elastic)


class EaseInBounce(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_bounce`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_bounce)


class EaseOutBounce(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_out_bounce`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_out_bounce)


class EaseInOutBounce(ApplyRateFunction):
    """Play an animation with the rate function :func:`.ease_in_out_bounce`."""

    def __init__(self, animation: _AnimationLike) -> None:
        super().__init__(animation, rate_functions.ease_in_out_bounce)
