"""A scene supporting zooming in on a specified section.


Examples
--------

.. manim:: UseZoomedScene
    :save_last_frame:

    class UseZoomedScene(ZoomedScene):
        def construct(self):
            dot = Dot().set_color(GREEN)
            self.add(dot)
            self.activate_zooming()
            dot.shift(LEFT)

.. manim:: ChangingZoomScale
    :save_last_frame:

    class ChangingZoomScale(ZoomedScene):
        def __init__(self, **kwargs):
            ZoomedScene.__init__(
                self,
                zoom_factor=0.3,
                zoomed_display_height=1,
                zoomed_display_width=3,
                image_frame_stroke_width=20,
                zoomed_camera_config={
                    "default_frame_stroke_width": 3,
                },
                **kwargs
            )

        def construct(self):
            dot = Dot().set_color(GREEN)
            sq = Circle(fill_opacity=1, radius=0.2).next_to(dot, RIGHT)
            self.add(dot, sq)
            self.activate_zooming()
            dot.shift(LEFT * 0.3)

            self.zoomed_camera.frame.scale(4)
            self.zoomed_camera.frame.shift(0.5 * DOWN)

"""

from __future__ import annotations

__all__ = ["ZoomedScene"]

from typing import TYPE_CHECKING, Any

from ..camera import Camera, MultiCamera
from ..constants import *
from ..mobject.types.image_mobject import ImageMobjectFromCamera
from ..scene.scene import Scene

if TYPE_CHECKING:
    from manim.typing import Point3DLike, Vector3D

# Note, any scenes from old videos using ZoomedScene will almost certainly
# break, as it was restructured.


class ZoomedScene(Scene):
    """This is a Scene with special configurations made for when
    a particular part of the scene must be zoomed in on and displayed
    separately.
    """

    def __init__(
        self,
        camera_class: type[Camera] = MultiCamera,
        zoomed_display_height: float = 3,
        zoomed_display_width: float = 3,
        zoomed_display_center: Point3DLike | None = None,
        zoomed_display_corner: Vector3D = UP + RIGHT,
        zoomed_display_corner_buff: float = DEFAULT_MOBJECT_TO_EDGE_BUFFER,
        zoomed_camera_config: dict[str, Any] = {
            "default_frame_stroke_width": 2,
            "background_opacity": 1,
        },
        zoomed_camera_image_mobject_config: dict[str, Any] = {},
        zoomed_camera_frame_starting_position: Point3DLike = ORIGIN,
        zoom_factor: float = 0.15,
        image_frame_stroke_width: float = 3,
        zoom_activated: bool = False,
        **kwargs: Any,
    ) -> None:
        self.zoomed_display_height = zoomed_display_height
        self.zoomed_display_width = zoomed_display_width
        self.zoomed_display_center = zoomed_display_center
        self.zoomed_display_corner = zoomed_display_corner
        self.zoomed_display_corner_buff = zoomed_display_corner_buff
        self.zoomed_camera_config = zoomed_camera_config
        self.zoomed_camera_image_mobject_config = zoomed_camera_image_mobject_config
        self.zoomed_camera_frame_starting_position = (
            zoomed_camera_frame_starting_position
        )
        self.zoom_factor = zoom_factor
        self.image_frame_stroke_width = image_frame_stroke_width
        self.zoom_activated = zoom_activated
        super().__init__(camera_class=camera_class, **kwargs)

    def setup(self) -> None:
        """This method is used internally by Manim to
        setup the scene for proper use.
        """
        super().setup()
        # Initialize camera and display
        zoomed_camera = Camera(**self.zoomed_camera_config)
        zoomed_display = ImageMobjectFromCamera(
            zoomed_camera, **self.zoomed_camera_image_mobject_config
        )
        zoomed_display.add_display_frame()
        for mob in zoomed_camera.frame, zoomed_display:
            mob.stretch_to_fit_height(self.zoomed_display_height)
            mob.stretch_to_fit_width(self.zoomed_display_width)
        zoomed_camera.frame.scale(self.zoom_factor)

        # Position camera and display
        zoomed_camera.frame.move_to(self.zoomed_camera_frame_starting_position)
        if self.zoomed_display_center is not None:
            zoomed_display.move_to(self.zoomed_display_center)
        else:
            zoomed_display.to_corner(
                self.zoomed_display_corner,
                buff=self.zoomed_display_corner_buff,
            )

        self.zoomed_camera = zoomed_camera
        self.zoomed_display = zoomed_display

    def activate_zooming(self) -> None:
        """This method is used to activate the zooming for the zoomed_camera."""
        self.zoom_activated = True
        assert isinstance(self.camera, MultiCamera)
        self.camera.add_image_mobject_from_camera(self.zoomed_display)
        # Drawn above the mobjects of the scene that keep the default z_index.
        self.zoomed_camera.frame.set_z_index(1)
        self.zoomed_display.set_z_index(1)
        self.add(self.zoomed_camera.frame, self.zoomed_display)

    def get_zoom_factor(self) -> float:
        """Returns the Zoom factor of the Zoomed camera.

        Defined as the ratio between the height of the zoomed camera and
        the height of the zoomed mini display.

        Returns
        -------
        float
            The zoom factor.
        """
        zoom_factor: float = (
            self.zoomed_camera.frame.height / self.zoomed_display.height
        )
        return zoom_factor
