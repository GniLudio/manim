from typing import Protocol, Self, runtime_checkable

from manim.animation.animation import Animation
from manim.animation.composition import AnimationGroup
from manim.mobject.mobject import Mobject

__all__ = [
    "Create",
]


class ShowPartial(AnimationGroup):
    def __init__(self, mobject: Mobject, *, lag_ratio: float) -> None:
        super().__init__(lag_ratio=lag_ratio)
        self.mobject = mobject

    def begin(self) -> None:
        pieces = self.mobject.family_members_with_points()
        self.animations = [ShowPartialPiece(sub) for sub in pieces]
        super().begin()
        return None


class Create(ShowPartial):
    def __init__(self, mobject: Mobject, *, lag_ratio: float = 1.0) -> None:
        super().__init__(mobject, lag_ratio=lag_ratio)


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
