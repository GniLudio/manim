"""The base class of animations, and waiting."""

from __future__ import annotations

from collections.abc import Callable
from copy import deepcopy
from typing import ClassVar

from manim.utils.defaults import settable_defaults

__all__ = [
    "Animation",
    "Wait",
]


@settable_defaults
class Animation:
    """An animation."""

    # Added by the settable_defaults decorator.
    set_default: ClassVar[Callable[..., None]]

    def begin(self) -> None:
        """Begin the animation.

        Prepares the animation before being played and should have no effect, like
        `interpolate(0)`, on its own.
        """
        pass

    def finish(self) -> None:
        """Finish the animation.

        Cleans up the animation before being played and should have no effect, like
        `interpolate(0)`, on its own.
        """
        pass

    def interpolate(self, alpha: float) -> None:
        """Set the animation progress.

        This method gets called for every frame during an animation.

        Parameters
        ----------
        alpha
            The progress to set the animation to, 0 meaning the start, 1 meaning the
            end. The ``rate_func`` of the play has already been applied to it.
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

    def __repr__(self) -> str:
        return self.__class__.__name__


class Wait(Animation):
    """Hold the scene without animating anything.

    How long is up to the play: pass ``run_time`` to :meth:`.Scene.play`, or use
    :meth:`.Scene.wait`.

    Parameters
    ----------
    stop_condition
        A function without arguments, called after every frame. The wait ends as soon
        as it returns a true value, or when the ``run_time`` of the play is over. The
        play is then never reused from the cache.
    frozen_frame
        If True, a play of only this wait draws a single frame, shows it for the whole
        ``run_time`` and runs no updaters. If False, it steps through every frame. If
        None (the default), the frame is frozen if nothing in the scene depends on time,
        see :meth:`.Scene.is_current_animation_frozen_frame`.

    Raises
    ------
    ValueError
        If a ``stop_condition`` is passed together with ``frozen_frame=True``.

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
        frozen_frame: bool | None = None,
    ) -> None:
        if stop_condition is not None and frozen_frame:
            raise ValueError("A frozen Wait cannot have a stop condition.")

        super().__init__()
        self.stop_condition = stop_condition
        self.frozen_frame = frozen_frame
