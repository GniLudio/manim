from collections.abc import Sequence
from typing import Protocol, Self, runtime_checkable

from manim.animation.animation import Animation
from manim.animation.composition import AnimationGroup
from manim.mobject.mobject import Mobject
from manim.utils.deprecation import deprecated
from manim.utils.rate_functions import reverse

__all__ = [
    "Create",
    "ShowPartial",
    "ShowPartialPiece",
]


class ShowPartial(AnimationGroup):
    def __init__(
        self,
        mobject: Mobject,
        *,
        lag_ratio: float,
        durations: Sequence[float] | None = None,
        apply_all_at_start: bool = True,
    ) -> None:
        super().__init__(lag_ratio=lag_ratio, apply_all_at_start=apply_all_at_start)
        self.mobject = mobject
        self.piece_durations = durations

    def begin(self) -> None:
        pieces = self.mobject.family_members_with_points()
        self.animations = tuple(ShowPartialPiece(piece) for piece in pieces)
        return super().begin()


class Create(ShowPartial):
    def __init__(
        self,
        mobject: Mobject,
        *,
        lag_ratio: float = 1.0,
        durations: Sequence[float] | None = None,
        apply_all_at_start: bool = True,
    ) -> None:
        super().__init__(
            mobject,
            lag_ratio=lag_ratio,
            durations=durations,
            apply_all_at_start=apply_all_at_start,
        )


@deprecated(replacement="Reverse(Create)")
class Uncreate(Create):
    def interpolate(self, alpha: float) -> None:
        alpha = reverse(alpha)
        return super().interpolate(alpha)


class ShowPartialPiece(Animation):
    def __init__(self, mobject: Mobject) -> None:
        super().__init__()
        if not isinstance(mobject, Partial):
            msg = "Mobject must have a 'pointwise_become_partial' method."
            raise TypeError(msg)
        self.mobject = mobject

    def begin(self) -> None:
        self._starting_mobject = self.mobject.copy()

    def interpolate(self, alpha: float) -> None:
        self.mobject.pointwise_become_partial(self._starting_mobject, 0, alpha)

    def finish(self) -> None:
        del self._starting_mobject


@runtime_checkable
class Partial(Protocol):
    def pointwise_become_partial(
        self, mobject: Mobject, a: float, b: float
    ) -> Self: ...
