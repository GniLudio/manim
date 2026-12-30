from typing import TYPE_CHECKING, Any, TypeAlias

from manim.animation.animation import Animation
from manim.mobject.mobject import AnimationBuilder

__all__ = [
    "AnimationLike",
    "as_animation",
]

if TYPE_CHECKING:
    AnimationLike: TypeAlias = Animation | AnimationBuilder[Any] | Any
else:
    AnimationLike: TypeAlias = Animation | AnimationBuilder[Any]


def as_animation(animation: AnimationLike) -> Animation:
    if not isinstance(animation, Animation | AnimationBuilder):
        msg = f"A {type(animation)} can't be turned into an animation."
        raise TypeError(msg)

    if not isinstance(animation, Animation):
        return animation.build()

    return animation
