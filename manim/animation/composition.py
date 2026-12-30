"""Animations made of other animations."""

from __future__ import annotations

from collections.abc import Sequence

from manim.animation.animation_like import AnimationLike, as_animation

from .animation import Animation

__all__ = [
    "AnimationGroup",
    "Succession",
]


class AnimationGroup(Animation):
    """Play several animations in one play, together or one after another.

    All animations take equally long, unless ``durations`` are given. The ``run_time``
    and ``rate_func`` of the play apply to the group as a whole.

    Each animation begins when its turn comes, so it can continue where the previous one
    has ended. Animations that overlap in time should change different mobjects.

    Every animation begins, is interpolated and finishes in each play, even if it is so
    short that no frame shows it, or if the ``rate_func`` never reaches it. If the
    ``rate_func`` runs backwards, the animations are undone in reverse order.

    Parameters
    ----------
    animations
        The animations to play. The builders returned by ``mobject.animate()`` are
        built right away.
    lag_ratio
        When the next animation starts, relative to the duration of the current one. By
        default, all start together; with 0.5, the next one starts when the current one
        is half done, and with 1, when it is over.
    durations
        How long each animation takes, relative to the others: with ``[1, 2]``, the
        second one takes twice as long as the first. How many seconds that is depends
        on the ``run_time`` of the play. By default, all take equally long.

    Raises
    ------
    TypeError
        If something else than an animation or an animation builder is passed.
    ValueError
        When played, if there are not as many ``durations`` as animations, if one of
        them is negative, or if all are 0.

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

    .. manim:: AnimationGroupSuccession

        class AnimationGroupSuccession(Scene):
            def construct(self):
                square = Square()
                self.add(square)
                self.play(
                    AnimationGroup(
                        Transform(square, Circle()),
                        Transform(square, Triangle()),
                        lag_ratio=1,
                    ),
                    run_time=2,
                    rate_func=there_and_back,
                )
    """

    def __init__(
        self,
        *animations: AnimationLike,
        lag_ratio: float = 0,
        durations: Sequence[float] | None = None,
        apply_all_at_start: bool = False,
    ) -> None:
        super().__init__()
        self.animations = animations
        self.lag_ratio = lag_ratio
        self.durations = durations or [1.0] * len(animations)
        self.apply_all_at_start = apply_all_at_start

    def begin(self) -> None:
        self._animations = [as_animation(animation) for animation in self.animations]
        self._timings = self._get_timings()
        self._last_alpha: float | None = None

        self._begun: set[Animation] = set()
        self._last_active: set[Animation] = set()

    def _get_timings(self) -> list[tuple[float, float]]:
        raw_timings: list[tuple[float, float]] = []
        start = 0.0
        for duration in self.durations:
            raw_timings.append((start, start + duration))
            start += duration * self.lag_ratio

        total = max(end for _, end in raw_timings)
        if total == 0:
            return raw_timings

        return [(start / total, end / total) for start, end in raw_timings]

    def interpolate(self, alpha: float) -> None:
        all_at_start = self.apply_all_at_start and self._last_alpha is None
        for animation, (start, end) in zip(
            self._animations, self._timings, strict=True
        ):
            active = start <= alpha <= end
            was_active = animation in self._last_active
            skipped = self._last_alpha is not None and (
                (self._last_alpha < start and alpha > end)
                or (alpha < start and self._last_alpha > end)
            )

            sub_alpha = _sub_alpha(alpha, start, end)

            if all_at_start:
                animation.begin()
                self._begun.add(animation)
                animation.interpolate(sub_alpha)
                self._last_active.add(animation)
            elif active:
                if animation not in self._begun:
                    animation.begin()
                    self._begun.add(animation)
                animation.interpolate(sub_alpha)
                self._last_active.add(animation)
            elif was_active:
                animation.interpolate(sub_alpha)
                self._last_active.remove(animation)
            elif skipped:
                if animation not in self._begun:
                    animation.begin()
                    self._begun.add(animation)
                animation.interpolate(sub_alpha)
                self._last_active.remove(animation)

        self._last_alpha = alpha

    def finish(self) -> None:
        for animation in self._animations:
            # TODO: Remove assert, just for testing purposes
            assert animation in self._begun
            animation.finish()
        del self._timings, self._last_alpha


class Succession(AnimationGroup):
    def __init__(
        self,
        *animations: AnimationLike,
        lag_ratio: float = 1.0,
        durations: Sequence[float] | None = None,
    ) -> None:
        super().__init__(*animations, lag_ratio=lag_ratio, durations=durations)


def _sub_alpha(alpha: float, start: float, end: float) -> float:
    """The progress of an animation that runs from ``start`` to ``end``.

    It stays within 0 and 1, except where the animation starts or ends with the group:
    there it follows rate functions that overshoot, such as ``ease_out_back``.
    """
    if alpha >= end:
        return 1
    if alpha <= start:
        return 0
    return (alpha - start) / (end - start)
