"""Animations made of other animations."""

from __future__ import annotations

__all__ = ["AnimationGroup"]

from collections.abc import Sequence
from typing import Any, cast

from ..mobject.mobject import AnimationBuilder, Mobject
from .animation import Animation


class AnimationGroup(Animation):
    """Play several animations in one play, together or one after another.

    The ``run_time`` and ``rate_func`` of the play apply to the group as a whole. Each
    animation begins when its turn comes, so it can continue where the previous one has
    ended. Those that overlap should change different mobjects.

    Parameters
    ----------
    animations
        The animations to play.
    durations
        How long each animation takes in proportion to the others: with ``[1, 2]``, the
        second takes twice as long as the first. The group is scaled to the ``run_time``
        of the play. By default, all take equally long.
    lag_ratio
        When the next animation starts, relative to the duration of the current one. By
        default, all start together; with 0.5, the next one starts when the current one
        is half done, and with 1, when it is over.

    Raises
    ------
    ValueError
        When played, if there are no animations or if ``durations`` does not have one
        number for each of them.

    Examples
    --------

    .. manim:: AnimationGroupLagRatio

        class AnimationGroupLagRatio(Scene):
            def construct(self):
                squares = VGroup(*[Square(side_length=1) for _ in range(4)]).arrange(RIGHT)
                circles = [Circle(radius=0.5).move_to(square) for square in squares]
                self.add(squares)
                self.play(
                    AnimationGroup(
                        *[Transform(s, c) for s, c in zip(squares, circles)],
                        lag_ratio=0.5,
                    ),
                    run_time=3,
                )

    .. manim:: AnimationGroupDurations

        class AnimationGroupDurations(Scene):
            def construct(self):
                dots = VGroup(Dot(color=RED), Dot(color=GREEN), Dot(color=BLUE))
                dots.arrange(DOWN, buff=1).shift(3 * LEFT)
                self.add(dots)
                self.play(
                    AnimationGroup(
                        *[Transform(dot, dot.copy().shift(6 * RIGHT)) for dot in dots],
                        durations=[1, 2, 3],
                    ),
                    run_time=3,
                )
    """

    def __init__(
        self,
        *animations: Animation | AnimationBuilder[Any] | Mobject[Any],
        durations: Sequence[float] | None = None,
        lag_ratio: float = 0,
    ) -> None:
        super().__init__()
        self.animations = animations
        self.durations = durations or [1.0] * len(self.animations)
        self.lag_ratio = lag_ratio

    def begin(self) -> None:
        if not self.animations:
            raise ValueError("AnimationGroup needs at least one animation.")

        for animation in self.animations:
            if not isinstance(animation, Animation | AnimationBuilder):
                msg = f"AnimationGroup needs animations or animation builders, not a {type(animation).__name__}."
                raise TypeError(msg)
        self._animations = [
            animation if isinstance(animation, Animation) else animation.build()
            for animation in cast("list[Animation | AnimationBuilder]", self.animations)
        ]

        timings: list[tuple[float, float]] = []
        start = 0.0
        for duration in self.durations:
            timings.append((start, start + duration))
            start += duration * self.lag_ratio
        total = max(end for _, end in timings) or 1
        self._timings = [(start / total, end / total) for start, end in timings]

        self._begun = [False] * len(self._animations)
        self._last_alpha = 0.0

    def interpolate(self, alpha: float) -> None:
        last_alpha, self._last_alpha = self._last_alpha, alpha
        parts = list(enumerate(zip(self._animations, self._timings, strict=True)))
        # If the group runs backwards, undo what is no longer reached, last one first.
        for index, (animation, (start, _)) in reversed(parts):
            if self._begun[index] and alpha < start <= last_alpha:
                animation.interpolate(0)
        for index, (animation, (start, end)) in parts:
            if alpha < start:
                continue
            if not self._begun[index]:
                animation.begin()
                self._begun[index] = True
            elif alpha >= end and last_alpha >= end:
                # Already over: later animations may have changed its mobject since.
                continue
            animation.interpolate(self._get_sub_alpha(alpha, start, end))

    def finish(self) -> None:
        for animation, begun in zip(self._animations, self._begun, strict=True):
            if begun:
                animation.finish()
        del self._timings, self._begun, self._last_alpha

    @staticmethod
    def _get_sub_alpha(alpha: float, start: float, end: float) -> float:
        """The progress of an animation that runs from ``start`` to ``end``."""
        if alpha >= end:
            return 1
        if alpha <= start:
            return 0
        return (alpha - start) / (end - start)
