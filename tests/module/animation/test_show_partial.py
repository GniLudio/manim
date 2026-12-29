from __future__ import annotations

import numpy as np
import pytest

from manim import (
    DOWN,
    RIGHT,
    UP,
    BackgroundRectangle,
    Cube,
    Dot,
    Group,
    ImageMobject,
    Line,
    PointCloudDot,
    Scene,
    Sphere,
    Square,
    VGroup,
)
from manim.animation.creation import ShowPartial, ShowPartialPiece
from manim.utils.rate_functions import ease_in_back, ease_out_back, linear


@pytest.mark.parametrize(
    ("alpha", "length"), [(-0.1, 0), (0, 0), (0.25, 0.25), (1, 1), (1.1, 1)]
)
def test_piece_shows_the_mobject_up_to_alpha(alpha, length):
    line = Line(0 * RIGHT, RIGHT)
    piece = ShowPartialPiece(line)
    piece.begin()
    piece.interpolate(alpha)
    np.testing.assert_allclose(line.points[0], 0 * RIGHT, atol=1e-9)
    np.testing.assert_allclose(line.points[-1], length * RIGHT, atol=1e-9)


def test_piece_leaves_submobjects_alone():
    child = Line(UP, UP + RIGHT)
    piece = ShowPartialPiece(Line(0 * RIGHT, RIGHT).add(child))
    piece.begin()
    piece.interpolate(0)
    assert child.get_length() == pytest.approx(1)


def test_piece_overshoot_hides_a_point_cloud():
    cloud = PointCloudDot()
    piece = ShowPartialPiece(cloud)
    piece.begin()
    piece.interpolate(-0.1)
    assert len(cloud.points) == 0


def test_piece_rejects_mobjects_that_cannot_be_shown_partially():
    image = ImageMobject(np.zeros((2, 2, 4), np.uint8))
    with pytest.raises(TypeError, match="ImageMobject cannot be shown partially"):
        ShowPartialPiece(image)
    with pytest.raises(TypeError, match="ImageMobject cannot be shown partially"):
        ShowPartial(Group(Square(), image))


@pytest.mark.parametrize("rate_func", [linear, ease_in_back, ease_out_back])
@pytest.mark.parametrize(
    "make",
    [
        lambda: VGroup(Square(), Line()),
        Cube,
        lambda: Sphere(resolution=(4, 4)),
        PointCloudDot,
        lambda: BackgroundRectangle(Square(), fill_opacity=0.5),
    ],
)
def test_play_ends_with_the_whole_mobject(dry_run, make, rate_func):
    mobject = make()
    original = mobject.copy()
    scene = Scene()
    scene.add(mobject)
    scene.play(ShowPartial(mobject), run_time=0.2, rate_func=rate_func)
    for part, whole in zip(mobject.get_family(), original.get_family(), strict=True):
        np.testing.assert_allclose(part.points, whole.points, atol=1e-9)
        if hasattr(whole, "triangles"):
            np.testing.assert_array_equal(part.triangles, whole.triangles)
        if isinstance(whole, BackgroundRectangle):
            assert part.fill_opacity == whole.fill_opacity


def test_play_can_be_repeated_backwards(dry_run):
    line = Line(0 * RIGHT, RIGHT)
    animation = ShowPartial(line)
    scene = Scene()
    scene.add(line)
    scene.play(animation)
    scene.play(animation, rate_func=lambda t: 1 - t)
    assert line.get_length() == pytest.approx(0)


def test_play_continues_from_the_state_at_its_turn(dry_run):
    dot = Dot()
    scene = Scene()
    scene.add(dot)
    scene.play(dot.animate().shift(DOWN), ShowPartial(dot), lag_ratio=1)
    np.testing.assert_allclose(dot.get_center(), DOWN, atol=1e-9)
