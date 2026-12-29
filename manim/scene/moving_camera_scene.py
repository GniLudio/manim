"""Deprecated: a scene whose camera can move. Every scene's camera can.

The examples show how to move the camera of any scene through its ``frame``.

Examples
--------

.. manim:: ChangingCameraWidth
    :save_last_frame:

    class ChangingCameraWidth(Scene):
        def construct(self) -> None:
            text = Text("Hello World").set_color(BLUE)
            self.add(text)
            self.camera.frame.save_state()
            self.camera.frame.set(width=text.width * 1.2)


.. manim:: ZoomToMobjects
    :save_last_frame:

    class ZoomToMobjects(Scene):
        def construct(self) -> None:
            s = Square(color=BLUE, fill_opacity=0.5).move_to(2 * LEFT)
            t = Triangle(color=YELLOW, fill_opacity=0.5).move_to(2 * RIGHT)
            self.add(s, t)
            self.camera.auto_zoom([s, t], margin=1)
"""

from __future__ import annotations

__all__ = ["MovingCameraScene"]

from typing import Any

from ..camera import Camera
from ..scene.scene import Scene
from ..utils.deprecation import deprecated


@deprecated(
    replacement="Scene",
    message="The camera of every scene has a movable frame and auto_zoom().",
)
class MovingCameraScene(Scene):
    """A :class:`.Scene`: the camera of every scene has a movable frame now."""

    def __init__(self, camera_class: type[Camera] = Camera, **kwargs: Any) -> None:
        super().__init__(camera_class=camera_class, **kwargs)
