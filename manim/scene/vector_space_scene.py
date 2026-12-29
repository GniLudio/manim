"""A scene suitable for vector spaces."""

from __future__ import annotations

__all__ = ["VectorScene", "LinearTransformationScene"]

from collections.abc import Callable, Iterable
from typing import TYPE_CHECKING, Any, cast

import numpy as np

from manim.mobject.geometry.line import Arrow, Line, Vector
from manim.mobject.geometry.polygram import Rectangle
from manim.mobject.graphing.coordinate_systems import Axes, NumberPlane
from manim.mobject.text.tex_mobject import MathTex, Tex
from manim.utils.config_ops import update_dict_recursively

from .._config import config
from ..constants import *
from ..mobject.mobject import Mobject
from ..mobject.types.vectorized_mobject import VGroup
from ..scene.scene import Scene
from ..utils.color import (
    BLUE_D,
    GREEN_C,
    GREY,
    PURE_YELLOW,
    RED_C,
    WHITE,
    ManimColor,
    ParsableManimColor,
)

if TYPE_CHECKING:
    from typing import Self

    from manim.typing import (
        ManimTextLabel,
        Point3D,
        Vector3D,
        Vector3DLike,
    )


X_COLOR = GREEN_C
Y_COLOR = RED_C
Z_COLOR = BLUE_D


# TODO: Much of this scene type seems dependent on the coordinate system chosen.
# That is, being centered at the origin with grid units corresponding to the
# arbitrary space units.  Change it!
#
# Also, methods I would have thought of as getters, like coords_to_vector, are
# actually doing a lot of animating.
class VectorScene(Scene):
    def __init__(self, basis_vector_stroke_width: float = 6.0, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.basis_vector_stroke_width = basis_vector_stroke_width

    def add_plane(self, **kwargs: Any) -> NumberPlane:
        """
        Adds a NumberPlane object to the background.

        Parameters
        ----------
        **kwargs
            Any valid keyword arguments accepted by NumberPlane.

        Returns
        -------
        NumberPlane
            The NumberPlane object.
        """
        plane = NumberPlane(**kwargs)
        self.add(plane)
        return plane

    def add_axes(
        self,
        color: ParsableManimColor | Iterable[ParsableManimColor] = WHITE,
    ) -> Axes:
        """
        Adds a pair of Axes to the Scene.

        Parameters
        ----------
        color
            The color of the axes. Defaults to WHITE.
        """
        axes = Axes(color=color, axis_config={"unit_size": 1})
        self.add(axes)
        return axes

    def lock_in_faded_grid(
        self, dimness: float = 0.7, axes_dimness: float = 0.5
    ) -> NumberPlane:
        """
        Add a faded NumberPlane and Axes over what the scene shows, and return the
        plane. Mobjects added afterwards are drawn over them.

        Parameters
        ----------
        dimness
            The required dimness of the NumberPlane

        axes_dimness
            The required dimness of the Axes.
        """
        plane = self.add_plane()
        axes = plane.get_axes()
        plane.fade(dimness)
        axes.set_color(WHITE)
        axes.fade(axes_dimness)
        self.add(axes)
        return plane

    def get_vector(self, numerical_vector: Vector3DLike, **kwargs: Any) -> Arrow:
        """
        Returns an arrow on the Plane given an input numerical vector.

        Parameters
        ----------
        numerical_vector
            The Vector to plot.
        **kwargs
            Any valid keyword argument of Arrow.

        Returns
        -------
        Arrow
            The Arrow representing the Vector.
        """
        return Arrow(
            # TODO
            # error: "VectorScene" has no attribute "plane"  [attr-defined]
            self.plane.coords_to_point(0, 0),  # type: ignore[attr-defined]
            self.plane.coords_to_point(*numerical_vector[:2]),  # type: ignore[attr-defined]
            buff=0,
            **kwargs,
        )

    def add_vector(
        self,
        vector: Arrow | Vector3DLike,
        color: ParsableManimColor | Iterable[ParsableManimColor] = PURE_YELLOW,
        **kwargs: Any,
    ) -> Arrow:
        """
        Returns the Vector after adding it to the Plane.

        Parameters
        ----------
        vector
            It can be a pre-made graphical vector, or the
            coordinates of one.

        color
            The string of the hex color of the vector.
            This is only taken into consideration if
            'vector' is not an Arrow. Defaults to YELLOW.

        **kwargs
            Any valid keyword argument of Arrow.
            These are only considered if vector is not
            an Arrow.

        Returns
        -------
        Arrow
            The arrow representing the vector.
        """
        if not isinstance(vector, Arrow):
            vector = Vector(np.asarray(vector), color=color, **kwargs)
        self.add(vector)
        return vector

    def get_basis_vectors(
        self,
        i_hat_color: ParsableManimColor | Iterable[ParsableManimColor] = X_COLOR,
        j_hat_color: ParsableManimColor | Iterable[ParsableManimColor] = Y_COLOR,
    ) -> VGroup[Vector]:
        """
        Returns a VGroup of the Basis Vectors (1,0) and (0,1)

        Parameters
        ----------
        i_hat_color
            The hex colour to use for the basis vector in the x direction

        j_hat_color
            The hex colour to use for the basis vector in the y direction

        Returns
        -------
        VGroup
            VGroup of the Vector Mobjects representing the basis vectors.
        """
        return VGroup(
            *(
                Vector(
                    np.asarray(vect),
                    color=color,
                    stroke_width=self.basis_vector_stroke_width,
                )
                for vect, color in [([1, 0], i_hat_color), ([0, 1], j_hat_color)]
            )
        )

    def get_basis_vector_labels(self, **kwargs: Any) -> VGroup[ManimTextLabel]:
        """
        Returns naming labels for the basis vectors.

        Parameters
        ----------
        **kwargs
            Any valid keyword arguments of get_vector_label:
                vector,
                label (str,MathTex)
                at_tip (bool=False),
                direction (str="left"),
                rotate (bool),
                color (str),
                label_scale_factor=VECTOR_LABEL_SCALE_FACTOR (int, float),
        """
        i_hat = self.get_basis_vectors().submobjects[0]
        j_hat = self.get_basis_vectors().submobjects[1]
        return VGroup(
            *(
                self.get_vector_label(
                    vect, label, color=color, label_scale_factor=1, **kwargs
                )
                for vect, label, color in [
                    (i_hat, "\\hat{\\imath}", X_COLOR),
                    (j_hat, "\\hat{\\jmath}", Y_COLOR),
                ]
            )
        )

    def get_vector_label(
        self,
        vector: Vector,
        label: ManimTextLabel | str,
        at_tip: bool = False,
        direction: str = "left",
        rotate: bool = False,
        color: ParsableManimColor | None = None,
        label_scale_factor: float = LARGE_BUFF - 0.2,
    ) -> ManimTextLabel:
        """
        Returns naming labels for the passed vector.

        Parameters
        ----------
        vector
            Vector Object for which to get the label.

        at_tip
            Whether or not to place the label at the tip of the vector.

        direction
            If the label should be on the "left" or right of the vector.
        rotate
            Whether or not to rotate it to align it with the vector.
        color
            The color to give the label.
        label_scale_factor
            How much to scale the label by.

        Returns
        -------
        :class:`~.ManimTextLabel`
            The rendered label mobject.
        """
        if isinstance(label, str):
            if len(label) == 1:
                label = rf"\vec{{\textbf{{{label}}}}}"
            label = MathTex(label)
            if color is None:
                prepared_color: ParsableManimColor = vector.get_color()
            else:
                prepared_color = color
            label.set_color(prepared_color)
        label.scale(label_scale_factor)
        label.add_background_rectangle()

        if at_tip:
            vect = vector.get_vector()
            vect /= np.linalg.norm(vect)
            label.next_to(vector.get_end(), vect, buff=SMALL_BUFF)
        else:
            angle = vector.get_angle()
            if not rotate:
                label.rotate(-angle, about_point=ORIGIN)
            if direction == "left":
                temp_shift_1: Vector3D = np.asarray(label.get_bottom())
                label.shift(-temp_shift_1 + 0.1 * UP)
            else:
                temp_shift_2: Vector3D = np.asarray(label.get_top())
                label.shift(-temp_shift_2 + 0.1 * DOWN)
            label.rotate(angle, about_point=ORIGIN)
            label.shift((vector.get_end() - vector.get_start()) / 2)
        return label

    def label_vector(
        self,
        vector: Vector,
        label: ManimTextLabel | str,
        **kwargs: Any,
    ) -> ManimTextLabel:
        """
        Shortcut method for creating a label for the vector and adding
        it to the scene.

        Parameters
        ----------
        vector
            The vector for which the label must be added.

        label
            The rendered label mobject or the string used to create one.

        **kwargs
            Any valid keyword argument of get_vector_label

        Returns
        -------
        :class:`~.ManimTextLabel`
            The rendered label mobject.
        """
        mathtex_label = self.get_vector_label(vector, label, **kwargs)
        self.add(mathtex_label)
        return mathtex_label

    def position_x_coordinate(
        self,
        x_coord: MathTex,
        x_line: Line,
        vector: Vector3DLike,
    ) -> MathTex:  # TODO Write DocStrings for this.
        x_coord.next_to(x_line, -np.sign(vector[1]) * UP)
        x_coord.set_color(X_COLOR)
        return x_coord

    def position_y_coordinate(
        self,
        y_coord: MathTex,
        y_line: Line,
        vector: Vector3DLike,
    ) -> MathTex:  # TODO Write DocStrings for this.
        y_coord.next_to(y_line, np.sign(vector[0]) * RIGHT)
        y_coord.set_color(Y_COLOR)
        return y_coord


class LinearTransformationScene(VectorScene):
    """
    This scene contains special methods that make it
    especially suitable for showing linear transformations.

    Parameters
    ----------
    include_background_plane
        Whether or not to include the background plane in the scene.
    include_foreground_plane
        Whether or not to include the foreground plane in the scene.
    background_plane_kwargs
        Parameters to be passed to :class:`NumberPlane` to adjust the background plane.
    foreground_plane_kwargs
        Parameters to be passed to :class:`NumberPlane` to adjust the foreground plane.
    show_coordinates
        Whether or not to include the coordinates for the background plane.
    show_basis_vectors
        Whether to show the basis x_axis -> ``i_hat`` and y_axis -> ``j_hat`` vectors.
    basis_vector_stroke_width
        The ``stroke_width`` of the basis vectors.
    i_hat_color
        The color of the ``i_hat`` vector.
    j_hat_color
        The color of the ``j_hat`` vector.
    leave_ghost_vectors
        Indicates the previous position of the basis vectors following a transformation.

    Examples
    -------

    .. manim:: LinearTransformationSceneExample
        :save_last_frame:

        class LinearTransformationSceneExample(LinearTransformationScene):
            def __init__(self, **kwargs):
                LinearTransformationScene.__init__(
                    self,
                    show_coordinates=True,
                    leave_ghost_vectors=True,
                    **kwargs
                )

            def construct(self):
                self.add_vector([2, 1])
    """

    def __init__(
        self,
        include_background_plane: bool = True,
        include_foreground_plane: bool = True,
        background_plane_kwargs: dict[str, Any] | None = None,
        foreground_plane_kwargs: dict[str, Any] | None = None,
        show_coordinates: bool = False,
        show_basis_vectors: bool = True,
        basis_vector_stroke_width: float = 6,
        i_hat_color: ParsableManimColor = X_COLOR,
        j_hat_color: ParsableManimColor = Y_COLOR,
        leave_ghost_vectors: bool = False,
        **kwargs: Any,
    ) -> None:
        super().__init__(**kwargs)

        self.include_background_plane = include_background_plane
        self.include_foreground_plane = include_foreground_plane
        self.show_coordinates = show_coordinates
        self.show_basis_vectors = show_basis_vectors
        self.basis_vector_stroke_width = basis_vector_stroke_width
        self.i_hat_color = ManimColor(i_hat_color)
        self.j_hat_color = ManimColor(j_hat_color)
        self.leave_ghost_vectors = leave_ghost_vectors
        self.background_plane_kwargs: dict[str, Any] = {
            "color": GREY,
            "axis_config": {
                "color": GREY,
            },
            "background_line_style": {
                "stroke_color": GREY,
                "stroke_width": 1,
            },
        }

        self.ghost_vectors: VGroup[VGroup] = VGroup()

        self.foreground_plane_kwargs: dict[str, Any] = {
            "x_range": np.array([-config.frame_width, config.frame_width, 1.0]),
            "y_range": np.array([-config.frame_width, config.frame_width, 1.0]),
            "faded_line_ratio": 1,
        }

        self.update_default_configs(
            (self.foreground_plane_kwargs, self.background_plane_kwargs),
            (foreground_plane_kwargs, background_plane_kwargs),
        )

    @staticmethod
    def update_default_configs(
        default_configs: Iterable[dict[str, Any]],
        passed_configs: Iterable[dict[str, Any] | None],
    ) -> None:
        for default_config, passed_config in zip(
            default_configs, passed_configs, strict=False
        ):
            if passed_config is not None:
                update_dict_recursively(default_config, passed_config)

    def setup(self) -> None:
        # The has_already_setup attr is to not break all the old Scenes
        if hasattr(self, "has_already_setup"):
            return
        self.has_already_setup = True
        self.background_mobjects: list[Mobject] = []
        self.foreground_mobjects: list[Mobject] = []
        self.transformable_mobjects: list[Mobject] = []
        self.moving_vectors: list[Mobject] = []
        self.transformable_labels: list[Any] = []
        self.moving_mobjects: list[Mobject] = []

        self.background_plane = NumberPlane(**self.background_plane_kwargs)

        if self.show_coordinates:
            self.background_plane.add_coordinates()
        if self.include_background_plane:
            self.add_background_mobject(self.background_plane)
        if self.include_foreground_plane:
            self.plane = NumberPlane(**self.foreground_plane_kwargs)
            self.add_transformable_mobject(self.plane)
        if self.show_basis_vectors:
            self.basis_vectors = self.get_basis_vectors(
                i_hat_color=self.i_hat_color,
                j_hat_color=self.j_hat_color,
            )
            self.moving_vectors += list(self.basis_vectors)
            self.i_hat, self.j_hat = self.basis_vectors
            self.add(self.basis_vectors)

    def add_special_mobjects(
        self, mob_list: list[Mobject], *mobs_to_add: Mobject
    ) -> None:
        """
        Adds mobjects to a separate list that can be tracked,
        if these mobjects have some extra importance.

        Parameters
        ----------
        mob_list
            The special list to which you want to add
            these mobjects.

        *mobs_to_add
            The mobjects to add.

        """
        for mobject in mobs_to_add:
            if mobject not in mob_list:
                mob_list.append(mobject)
                self.add(mobject)

    def add_background_mobject(self, *mobjects: Mobject) -> None:
        """
        Adds the mobjects to the special list
        self.background_mobjects.

        Parameters
        ----------
        *mobjects
            The mobjects to add to the list.
        """
        self.add_special_mobjects(self.background_mobjects, *mobjects)

    def add_foreground_mobject(self, *mobjects: Mobject) -> None:
        """
        Adds the mobjects to the special list
        self.foreground_mobjects and sets their
        :attr:`~.Mobject.z_index` to 1, so they are drawn above
        the mobjects with the default z_index.

        Parameters
        ----------
        *mobjects
            The mobjects to add to the list
        """
        for mobject in mobjects:
            mobject.set_z_index(1)
        self.add_special_mobjects(self.foreground_mobjects, *mobjects)

    def add_transformable_mobject(self, *mobjects: Mobject) -> None:
        """
        Adds the mobjects to the special list
        self.transformable_mobjects.

        Parameters
        ----------
        *mobjects
            The mobjects to add to the list.
        """
        self.add_special_mobjects(self.transformable_mobjects, *mobjects)

    def add_moving_mobject(
        self, mobject: Mobject, target_mobject: Mobject | None = None
    ) -> None:
        """
        Adds the mobject to the special list
        self.moving_mobject, and adds a property
        to the mobject called mobject.target, which
        keeps track of what the mobject will move to
        or become etc.

        Parameters
        ----------
        mobject
            The mobjects to add to the list

        target_mobject
            What the moving_mobject goes to, etc.
        """
        mobject.target = target_mobject
        self.add_special_mobjects(self.moving_mobjects, mobject)

    def get_ghost_vectors(self) -> VGroup[VGroup]:
        """
        Returns all ghost vectors ever added to ``self``. Each element is a ``VGroup`` of
        two ghost vectors.
        """
        return self.ghost_vectors

    def get_unit_square(
        self,
        color: ParsableManimColor | Iterable[ParsableManimColor] = PURE_YELLOW,
        opacity: float = 0.3,
        stroke_width: float = 3,
    ) -> Rectangle:
        """
        Returns a unit square for the current NumberPlane.

        Parameters
        ----------
        color
            The string of the hex color code of the color wanted.

        opacity
            The opacity of the square

        stroke_width
            The stroke_width in pixels of the border of the square

        Returns
        -------
        Square
        """
        square = self.square = Rectangle(
            color=color,
            width=self.plane.get_x_unit_size(),
            height=self.plane.get_y_unit_size(),
            stroke_color=color,
            stroke_width=stroke_width,
            fill_color=color,
            fill_opacity=opacity,
        )
        square.move_to(self.plane.coords_to_point(0, 0), DL)
        return square

    def add_unit_square(self, **kwargs: Any) -> Self:
        """
        Adds a unit square to the scene via
        self.get_unit_square.

        Parameters
        ----------
        **kwargs
            Any valid keyword arguments of
            self.get_unit_square()

        Returns
        -------
        Square
            The unit square.
        """
        square = self.get_unit_square(**kwargs)
        self.add_transformable_mobject(square)
        self.bring_to_front(*self.moving_vectors)
        self.square = square
        return self

    def add_vector(
        self,
        vector: Arrow | list | tuple | np.ndarray,
        color: ParsableManimColor = PURE_YELLOW,
        **kwargs: Any,
    ) -> Arrow:
        """
        Adds a vector to the scene, and puts it in the special
        list self.moving_vectors.

        Parameters
        ----------
        vector
            It can be a pre-made graphical vector, or the
            coordinates of one.

        color
            The string of the hex color of the vector.
            This is only taken into consideration if
            'vector' is not an Arrow. Defaults to YELLOW.

        **kwargs
            Any valid keyword argument of VectorScene.add_vector.

        Returns
        -------
        Arrow
            The arrow representing the vector.
        """
        vector = super().add_vector(vector, color=color, **kwargs)
        self.moving_vectors.append(vector)
        return vector

    def add_transformable_label(
        self,
        vector: Vector,
        label: MathTex | str,
        transformation_name: str | MathTex = "L",
        new_label: str | MathTex | None = None,
        **kwargs: Any,
    ) -> MathTex:
        """
        Method for creating a transformable label for the vector and
        adding it to the scene.

        Parameters
        ----------
        vector
            The vector for which the label must be added.

        label
            The MathTex/string of the label.

        transformation_name
            The name to give the transformation as a label.

        new_label
            What the label should display after a Linear Transformation

        **kwargs
            Any valid keyword argument of get_vector_label

        Returns
        -------
        :class:`~.MathTex`
            The MathTex of the label.
        """
        # TODO: Clear up types in this function. This is currently a mess.
        label_mob = self.label_vector(vector, label, **kwargs)
        label_mob_any = cast(Any, label_mob)
        if new_label:
            label_mob_any.target_text = new_label
        else:
            label_mob_any.target_text = (
                f"{transformation_name}({label_mob.get_tex_string()})"
            )
        label_mob_any.vector = vector
        label_mob_any.kwargs = kwargs
        self.transformable_labels.append(label_mob)
        return cast(MathTex, label_mob)

    def add_title(
        self,
        title: str | MathTex | Tex,
        scale_factor: float = 1.5,
    ) -> Self:
        """
        Adds a title, after scaling it, adding a background rectangle,
        moving it to the top and adding it to foreground_mobjects adding
        it as a local variable of self. Returns the Scene.

        Parameters
        ----------
        title
            What the title should be.

        scale_factor
            How much the title should be scaled by.

        Returns
        -------
        LinearTransformationScene
            The scene with the title added to it.
        """
        if not isinstance(title, Mobject):
            title = Tex(title).scale(scale_factor)
        title.to_edge(UP)
        title.add_background_rectangle()
        self.add_foreground_mobject(title)
        self.title = title
        return self

    def get_matrix_transformation(
        self, matrix: np.ndarray | list | tuple
    ) -> Callable[[Point3D], Point3D]:
        """
        Returns a function corresponding to the linear
        transformation represented by the matrix passed.

        Parameters
        ----------
        matrix
            The matrix.
        """
        return self.get_transposed_matrix_transformation(np.array(matrix).T)

    def get_transposed_matrix_transformation(
        self, transposed_matrix: np.ndarray | list | tuple
    ) -> Callable[[Point3D], Point3D]:
        """
        Returns a function corresponding to the linear
        transformation represented by the transposed
        matrix passed.

        Parameters
        ----------
        transposed_matrix
            The matrix.
        """
        transposed_matrix = np.array(transposed_matrix)
        if transposed_matrix.shape == (2, 2):
            new_matrix = np.identity(3)
            new_matrix[:2, :2] = transposed_matrix
            transposed_matrix = new_matrix
        elif transposed_matrix.shape != (3, 3):
            raise ValueError("Matrix has bad dimensions")
        return lambda point: np.dot(point, transposed_matrix)
