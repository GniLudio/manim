"""Animations made of other animations."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence
from typing import Any

from manim.animation.animation_like import AnimationLike, as_animation
from manim.mobject.mobject import Mobject

from .animation import Animation

__all__ = [
    "AnimationGroup",
    "Succession",
    "LaggedStart",
    "LaggedStartMap",
]


DEFAULT_LAGGED_START_LAG_RATIO: float = 0.05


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
        self.durations = durations
        self.apply_all_at_start = apply_all_at_start

    def begin(self) -> None:
        if not self.animations:
            msg = "Needs at least one animation"
            raise ValueError(msg)
        self._animations = [as_animation(animation) for animation in self.animations]
        self._timings = self._get_timings()
        self._last_alpha: float | None = None
        self._begun: set[Animation] = set()
        self._last_active: set[Animation] = set()

    def interpolate(self, alpha: float) -> None:
        all_at_start = self.apply_all_at_start and self._last_alpha is None
        timed_animations = list(zip(self._animations, self._timings, strict=True))

        for animation, (start, end) in timed_animations:
            active = start <= alpha <= end
            was_active = animation in self._last_active
            skipped = self._last_alpha is not None and (
                (self._last_alpha < start and end < alpha)
                or (alpha < start and end < self._last_alpha)
            )
            if not (all_at_start or active or was_active or skipped):
                continue

            if animation not in self._begun:
                animation.begin()
                self._begun.add(animation)
            animation.interpolate(self._sub_alpha(alpha, start, end))
            if active:
                self._last_active.add(animation)
            else:
                self._last_active.discard(animation)

        self._last_alpha = alpha

    def finish(self) -> None:
        for animation in self._animations:
            assert animation in self._begun
            animation.finish()
        del self._timings, self._last_alpha

    def _get_timings(self) -> list[tuple[float, float]]:
        raw_timings: list[tuple[float, float]] = []
        start = 0.0
        for duration in self.durations or [1.0] * len(self.animations):
            raw_timings.append((start, start + duration))
            start += duration * self.lag_ratio

        total = max(end for _, end in raw_timings)
        if total == 0:
            return raw_timings

        return [(start / total, end / total) for start, end in raw_timings]

    def _sub_alpha(self, alpha: float, start: float, end: float) -> float:
        """The progress of an animation that runs from ``start`` to ``end``.

        It stays within 0 and 1, except where the animation starts or ends with the group:
        there it follows rate functions that overshoot, such as ``ease_out_back``.
        """
        if alpha >= end:
            return 1
        if alpha <= start:
            return 0
        return (alpha - start) / (end - start)


class Succession(AnimationGroup):
    def __init__(
        self,
        *animations: AnimationLike,
        lag_ratio: float = 1.0,
        durations: Sequence[float] | None = None,
    ) -> None:
        super().__init__(*animations, lag_ratio=lag_ratio, durations=durations)


class LaggedStart(AnimationGroup):
    """Play several animations, each starting shortly after the previous one.

    Parameters
    ----------
    animations
        The animations to play.
    lag_ratio
        When the next animation starts, relative to the duration of the current one. By
        default, it starts when 5% of the current one is done.
    durations
        How long each animation takes, relative to the others, see
        :class:`.AnimationGroup`.
    apply_all_at_start
        Whether all animations begin with the group, and show their first frame until
        their turn comes. For example, mobjects that are yet to be created stay hidden.
        If False, each animation leaves its mobject alone until its turn comes.

    Examples
    --------

    .. manim:: LaggedStartExample

        class LaggedStartExample(Scene):
            def construct(self):
                title = Text("lag_ratio = 0.25").to_edge(UP)

                dot1 = Dot(point=LEFT * 2 + UP, radius=0.16)
                dot2 = Dot(point=LEFT * 2, radius=0.16)
                dot3 = Dot(point=LEFT * 2 + DOWN, radius=0.16)
                line_25 = DashedLine(
                    start=LEFT + UP * 2,
                    end=LEFT + DOWN * 2,
                    color=RED
                )
                label = Text("25%", font_size=24).next_to(line_25, UP)
                self.add(title, dot1, dot2, dot3, line_25, label)

                self.play(
                    LaggedStart(
                        Smooth(dot1.animate().shift(RIGHT * 4)),
                        Smooth(dot2.animate().shift(RIGHT * 4)),
                        Smooth(dot3.animate().shift(RIGHT * 4)),
                        lag_ratio=0.25,
                    ),
                    run_time=4,
                    rate_func=linear,
                )
    """

    def __init__(
        self,
        *animations: AnimationLike,
        lag_ratio: float = DEFAULT_LAGGED_START_LAG_RATIO,
        durations: Sequence[float] | None = None,
        apply_all_at_start: bool = True,
    ) -> None:
        super().__init__(
            *animations,
            lag_ratio=lag_ratio,
            durations=durations,
            apply_all_at_start=apply_all_at_start,
        )


class LaggedStartMap(LaggedStart):
    """Play the same animation for each submobject of a mobject, as a :class:`.LaggedStart`.

    Parameters
    ----------
    animation_class
        The animation to play for each submobject: an animation class, or a function
        that returns an animation.
    mobject
        The mobject whose submobjects are animated.
    arg_creator
        A function that takes a submobject and returns the positional arguments for
        ``animation_class``. By default, that is only the submobject itself.
    lag_ratio
        When the next animation starts, relative to the duration of the current one. It
        is not passed to ``animation_class``.
    durations
        How long each animation takes, relative to the others, see
        :class:`.AnimationGroup`. They are not passed to ``animation_class``.
    apply_all_at_start
        Whether all animations begin with the group, see :class:`.LaggedStart`. It is
        not passed to ``animation_class``.
    kwargs
        Further keyword arguments for ``animation_class``.

    Examples
    --------

    .. manim:: LaggedStartMapExample

        class LaggedStartMapExample(Scene):
            def construct(self):
                title = Tex("LaggedStartMap").to_edge(UP, buff=LARGE_BUFF)
                dots = VGroup(
                    *[Dot(radius=0.16) for _ in range(35)]
                ).arrange_in_grid(rows=5, cols=7, buff=MED_LARGE_BUFF)
                self.add(dots, title)

                # Animate yellow ripple effect
                for mob in dots, title:
                    self.play(
                        LaggedStartMap(
                            ThereAndBack,
                            mob,
                            lambda m: (m.animate().set_color(YELLOW),),
                            lag_ratio=0.1,
                        ),
                        run_time=2,
                        rate_func=linear,
                    )
    """

    def __init__(
        self,
        animation_class: Callable[..., AnimationLike],
        mobject: Mobject[Any],
        arg_creator: Callable[[Mobject], Iterable[Any]] | None = None,
        *,
        lag_ratio: float = DEFAULT_LAGGED_START_LAG_RATIO,
        durations: Sequence[float] | None = None,
        apply_all_at_start: bool = True,
        **kwargs: Any,
    ) -> None:
        super().__init__(
            *(
                animation_class(
                    *(arg_creator(submobject) if arg_creator else (submobject,)),
                    **kwargs,
                )
                for submobject in mobject.submobjects
            ),
            lag_ratio=lag_ratio,
            durations=durations,
            apply_all_at_start=apply_all_at_start,
        )
