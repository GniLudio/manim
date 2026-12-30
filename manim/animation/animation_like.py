from typing import TYPE_CHECKING, Protocol, TypeAlias, runtime_checkable

from manim.animation.animation import Animation

if TYPE_CHECKING:
    from manim.mobject.mobject import Mobject

__all__ = [
    "AnimationLike",
    "as_animation",
]


@runtime_checkable
class IAnimationBuilder(Protocol):
    def build(self) -> Animation: ...


# Includes 'Mobject' so that type checkers don't complain about the .animate syntax
if TYPE_CHECKING:
    AnimationLike: TypeAlias = Animation | IAnimationBuilder | Mobject
else:
    AnimationLike: TypeAlias = Animation | IAnimationBuilder


def as_animation(animation: AnimationLike) -> Animation:
    if isinstance(animation, Animation):
        return animation
    elif isinstance(animation, IAnimationBuilder):
        return animation.build()
    else:
        msg = f"A {type(animation)} can't be turned into an animation."
        raise TypeError(msg)
