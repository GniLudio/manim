"""Animations transforming one mobject into another."""

from __future__ import annotations

__all__ = ["Transform"]

from typing import TYPE_CHECKING

from ..constants import OUT
from ..mobject.mobject import Mobject
from ..utils.paths import path_along_arc, path_along_circles
from .animation import Animation

if TYPE_CHECKING:
    from ..typing import PathFuncType, Point3DLike_Array, Vector3DLike


class Transform(Animation):
    """Transform a mobject into the shape and colors of another one.

    ``mobject`` changes and stays in the scene; ``target_mobject`` is neither changed
    nor added. Add ``mobject`` to the scene before the play.

    Parameters
    ----------
    mobject
        The mobject to transform.
    target_mobject
        The mobject it looks like at the end.
    path_func
        The path along which the points of ``mobject`` move to those of
        ``target_mobject``, see :mod:`.utils.paths`. If given, the ``path_arc``
        arguments are not used.
    path_arc
        The angle (in radians) of the arc along which the points move. Positive angles
        move counterclockwise. By default, they move in straight lines.
    path_arc_axis
        The axis of the arc.
    path_arc_centers
        The centers of the circles along which the points move by the angle
        ``path_arc``, see :func:`.path_along_circles`.
    kwargs
        Further keyword arguments of :class:`.Animation`.

    Examples
    --------

    .. manim:: SquareToCircleTransform

        class SquareToCircleTransform(Scene):
            def construct(self):
                square = Square(color=BLUE, fill_opacity=0.5)
                circle = Circle(color=PINK, fill_opacity=0.5)
                self.add(square)
                self.play(Transform(square, circle))

    To transform several mobjects in one play, group them:

    .. manim:: TransformPathArc

        class TransformPathArc(Scene):
            def construct(self):
                dots = VGroup(*[Dot(color=c) for c in (RED, GREEN, BLUE)])
                dots.arrange(DOWN, buff=1).shift(2 * LEFT)
                target = dots.copy().shift(4 * RIGHT)
                self.add(dots)
                self.play(Transform(dots, target, path_arc=90 * DEGREES), run_time=2)

    See also
    --------
    :meth:`.Mobject.become`, :meth:`.Mobject.interpolate`, :meth:`.Mobject.align_data`
    """

    def __init__(
        self,
        mobject: Mobject,
        target_mobject: Mobject,
        *,
        path_func: PathFuncType | None = None,
        path_arc_centers: Point3DLike_Array | None = None,
        path_arc_axis: Vector3DLike = OUT,
        path_arc: float = 0,
    ) -> None:
        super().__init__()
        self.mobject = mobject
        self.target = target_mobject
        self.path_func = (
            path_func
            if path_func is not None
            else path_along_circles(path_arc, path_arc_centers, path_arc_axis)
            if path_arc_centers is not None
            else path_along_arc(path_arc, path_arc_axis)
        )

    def begin(self) -> None:
        target = self.target.copy()
        self.mobject.align_data(target)
        start = self.mobject.copy()
        # Each member that is drawn, with its state at the start and at the end.
        self._parts = list(
            zip(
                self.mobject.family_members_with_points(),
                start.family_members_with_points(),
                target.family_members_with_points(),
                strict=True,
            )
        )

    def interpolate(self, alpha: float) -> None:
        for sub, sub_start, sub_target in self._parts:
            sub.interpolate(sub_start, sub_target, alpha, self.path_func)

    def finish(self) -> None:
        del self._parts
