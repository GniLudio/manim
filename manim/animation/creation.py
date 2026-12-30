from collections.abc import Sequence
from typing import Any, Protocol, Self, runtime_checkable

from manim.animation.animation import Animation
from manim.animation.composition import AnimationGroup
from manim.mobject.mobject import Mobject
from manim.utils.bezier import integer_interpolate
from manim.utils.color import ParsableManimColor
from manim.utils.deprecation import deprecated
from manim.utils.rate_functions import reverse

__all__ = [
    "Create",
    "DrawBorderThenFill",
    "DrawBorderThenFillPiece",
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
        super().__init__(
            lag_ratio=lag_ratio,
            durations=durations,
            apply_all_at_start=apply_all_at_start,
        )
        self.mobject = mobject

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


class DrawBorderThenFill(AnimationGroup):
    """Draw the border first and then show the fill.

    Parameters
    ----------
    mobject
        The mobject to draw.
    lag_ratio
        When the next part of ``mobject`` starts, relative to the duration of the
        current one. By default, all parts are drawn together.
    durations
        How long each part takes, relative to the others, see :class:`.AnimationGroup`.
    apply_all_at_start
        Whether parts whose turn is yet to come are hidden.
    stroke_width
        The width of the border while it is drawn.
    stroke_color
        The color of the border while it is drawn. By default, each part uses its
        stroke color, and meshes without outlines use their color.

    Examples
    --------

    .. manim:: ShowDrawBorderThenFill

        class ShowDrawBorderThenFill(Scene):
            def construct(self):
                square = Square(fill_opacity=1, fill_color=ORANGE)
                self.add(square)
                self.play(
                    DrawBorderThenFill(square), run_time=2, rate_func=double_smooth
                )
    """

    def __init__(
        self,
        mobject: Mobject,
        *,
        lag_ratio: float = 0.0,
        durations: Sequence[float] | None = None,
        apply_all_at_start: bool = True,
        stroke_width: float = 2,
        stroke_color: ParsableManimColor | None = None,
    ) -> None:
        super().__init__(
            lag_ratio=lag_ratio,
            durations=durations,
            apply_all_at_start=apply_all_at_start,
        )
        self.mobject = mobject
        self.stroke_width = stroke_width
        self.stroke_color = stroke_color

    def begin(self) -> None:
        pieces = self.mobject.family_members_with_points()
        self.animations = tuple(
            DrawBorderThenFillPiece(
                piece, stroke_width=self.stroke_width, stroke_color=self.stroke_color
            )
            for piece in pieces
        )
        return super().begin()


class DrawBorderThenFillPiece(Animation):
    def __init__(
        self,
        mobject: Mobject,
        *,
        stroke_width: float = 2,
        stroke_color: ParsableManimColor | None = None,
    ) -> None:
        super().__init__()
        if not isinstance(mobject, PartialWithStyle):
            msg = (
                "Mobject must have 'pointwise_become_partial', 'set_fill', "
                "'set_stroke' and 'match_style' methods."
            )
            raise TypeError(msg)
        self.mobject = mobject
        self.stroke_width = stroke_width
        self.stroke_color = stroke_color

    def begin(self) -> None:
        self._starting_mobject = self.mobject.copy()
        self._outline = self.mobject.copy()
        self._outline.set_fill(opacity=0, family=False)
        self._outline.set_stroke(
            color=self._get_outline_color(), width=self.stroke_width, family=False
        )

    def interpolate(self, alpha: float) -> None:
        phase, sub_alpha = integer_interpolate(0, 2, alpha)
        if phase == 0:
            self.mobject.pointwise_become_partial(self._outline, 0, sub_alpha)
            self.mobject.match_style(self._outline, family=False)
        else:
            # Interpolating does not bring back the hidden triangles of a mesh.
            self.mobject.pointwise_become_partial(self._outline, 0, 1)
            self.mobject.interpolate(self._outline, self._starting_mobject, sub_alpha)

    def finish(self) -> None:
        del self._starting_mobject, self._outline

    def _get_outline_color(self) -> ParsableManimColor:
        if self.stroke_color is not None:
            return self.stroke_color
        if self._outline.get_stroke_width() > 0:
            return self._outline.get_stroke_color()
        return self._outline.get_color()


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


@runtime_checkable
class PartialWithStyle(Partial, Protocol):
    def set_fill(self, *args: Any, **kwargs: Any) -> Self: ...

    def set_stroke(self, *args: Any, **kwargs: Any) -> Self: ...

    def match_style(self, mobject: Any, family: bool = True) -> Self: ...
