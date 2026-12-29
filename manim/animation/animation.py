"""The base class of animations, and waiting."""

from __future__ import annotations

from .._config import logger
from ..utils.defaults import settable_defaults

__all__ = ["Animation", "Wait"]


from collections.abc import Callable
from copy import deepcopy
from typing import ClassVar


@settable_defaults
class Animation:
    """An animation.

    An animation changes something in the scene while it is played. This class is a
    placeholder that changes nothing: playing it holds the scene. Subclasses override
    :meth:`interpolate`, and keep the mobjects they change themselves.

    How long an animation takes and at what pace is up to the play: pass ``run_time``
    and ``rate_func`` to :meth:`.Scene.play`.

    Parameters
    ----------
    name
        The name of the animation. This gets displayed while rendering the animation.
        Defaults to the name of the class.

    """

    # Added by the settable_defaults decorator.
    set_default: ClassVar[Callable[..., None]]

    def __init__(
        self,
        *,
        name: str | None = None,
    ) -> None:
        self.name = self.__class__.__name__ if name is None else name

        if hasattr(self, "CONFIG"):
            logger.error(
                (
                    "CONFIG has been removed from ManimCommunity.",
                    "Please use keyword arguments instead.",
                ),
            )

    def __repr__(self) -> str:
        return self.name

    def begin(self) -> None:
        """Begin the animation.

        This method is called right as an animation is being played. As much
        initialization as possible, especially any mobject copying, should live in this
        method. The play then calls :meth:`interpolate` for the first time. Does nothing
        by default.
        """
        pass

    def finish(self) -> None:
        """Finish the animation.

        This method gets called when the animation is over, after the last call of
        :meth:`interpolate`. Does nothing by default.
        """
        pass

    def copy(self) -> Animation:
        """Create a copy of the animation.

        Returns
        -------
        Animation
            A copy of ``self``
        """
        return deepcopy(self)

    # Methods for interpolation, the mean of an Animation

    def interpolate(self, alpha: float) -> None:
        """Set the animation progress.

        This method gets called for every frame during an animation. Does nothing by
        default; subclasses override it.

        Parameters
        ----------
        alpha
            The progress to set the animation to, 0 meaning the start, 1 meaning the
            end. The ``rate_func`` of the play has already been applied to it.
        """
        pass


class Wait(Animation):
    """Hold the scene without animating anything.

    How long is up to the play: pass ``run_time`` to :meth:`.Scene.play`. Updaters keep
    running in the meantime.

    Parameters
    ----------
    stop_condition
        A function without arguments, called after every frame. The wait ends as soon
        as it returns a true value, or when the ``run_time`` of the play is over. The
        play is then never reused from the cache.
    name
        The name of the animation, see :class:`.Animation`.

    Examples
    --------

    .. manim:: WaitExample

        class WaitExample(Scene):
            def construct(self):
                square = Square()
                self.add(square)
                self.play(Wait(), run_time=0.5)
                self.play(Transform(square, Circle()))
                self.play(Wait(), run_time=0.5)

    Wait until a moving mobject has arrived, for at most ten seconds:

    .. manim:: WaitForConditionExample

        class WaitForConditionExample(Scene):
            def construct(self):
                dot = Dot(3 * LEFT)
                dot.add_updater(lambda mob, dt: mob.shift(2 * dt * RIGHT))
                self.add(dot)
                self.play(Wait(stop_condition=lambda: dot.get_x() >= 0), run_time=10)
    """

    def __init__(
        self,
        *,
        stop_condition: Callable[[], bool] | None = None,
    ) -> None:
        super().__init__()
        self.stop_condition = stop_condition
