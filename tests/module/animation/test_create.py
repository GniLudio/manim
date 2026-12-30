from __future__ import annotations

import numpy as np
import pytest

from manim import (
    DOWN,
    RIGHT,
    UP,
    AnimationGroup,
    BackgroundRectangle,
    Circle,
    Create,
    Cube,
    Dot,
    Group,
    ImageMobject,
    Line,
    Mobject,
    PointCloudDot,
    Scene,
    Sphere,
    Square,
    VGroup,
    Wait,
)
from manim.utils.rate_functions import ease_in_back, ease_out_back, linear


def lines():
    return VGroup(Line(0 * RIGHT, RIGHT), Line(UP, UP + RIGHT))


def lengths(group):
    return [line.get_length() for line in group]


@pytest.mark.parametrize(
    ("lag_ratio", "expected"), [(0, [0.5, 0.5]), (0.5, [0.75, 0.25]), (1, [1, 0])]
)
def test_draws_the_parts_with_lag_ratio(lag_ratio, expected):
    group = lines()
    animation = Create(group, lag_ratio=lag_ratio)
    animation.begin()
    animation.interpolate(0.5)
    np.testing.assert_allclose(lengths(group), expected, atol=1e-9)


@pytest.mark.parametrize(
    ("durations", "expected"),
    [([1, 1], [1, 0]), ([3, 1], [2 / 3, 0]), ([1, 3], [1, 1 / 3])],
)
def test_draws_the_parts_with_durations(durations, expected):
    group = lines()
    animation = Create(group, durations=durations)
    animation.begin()
    for alpha in (0, 0.5):
        animation.interpolate(alpha)
    np.testing.assert_allclose(lengths(group), expected, atol=1e-9)


def test_hides_all_parts_at_the_start():
    group = lines()
    animation = Create(group)
    animation.begin()
    animation.interpolate(0)
    np.testing.assert_allclose(lengths(group), [0, 0], atol=1e-9)


def test_draws_parts_that_have_submobjects_themselves():
    child = Line(UP, UP + RIGHT)
    parent = Line(0 * RIGHT, RIGHT).add(child)
    animation = Create(parent)
    animation.begin()
    animation.interpolate(0.25)
    np.testing.assert_allclose(parent.points[-1], 0.5 * RIGHT, atol=1e-9)
    np.testing.assert_allclose(child.points[-1], UP, atol=1e-9)


@pytest.mark.parametrize("rate_func", [linear, ease_in_back, ease_out_back])
@pytest.mark.parametrize(
    "make",
    [
        lines,
        Cube,
        lambda: Sphere(resolution=(4, 4)),
        PointCloudDot,
        lambda: Group(Square(), Sphere(resolution=(4, 4))),
        lambda: BackgroundRectangle(Square(), fill_opacity=0.5),
    ],
)
def test_ends_with_the_whole_mobject(dry_run, make, rate_func):
    mobject = make()
    original = mobject.copy()
    scene = Scene()
    scene.add(mobject)
    scene.play(Create(mobject), run_time=0.2, rate_func=rate_func)
    for part, whole in zip(mobject.get_family(), original.get_family(), strict=True):
        np.testing.assert_allclose(part.points, whole.points, atol=1e-9)
        if hasattr(whole, "triangles"):
            np.testing.assert_array_equal(part.triangles, whole.triangles)
        if isinstance(whole, BackgroundRectangle):
            assert part.fill_opacity == whole.fill_opacity


def test_overshoot_does_not_show_a_point_cloud():
    cloud = PointCloudDot()
    animation = Create(cloud)
    animation.begin()
    animation.interpolate(-0.1)
    assert len(cloud.points) == 0


def test_backwards_erases_and_can_be_repeated(dry_run):
    group = lines()
    animation = Create(group)
    scene = Scene()
    scene.add(group)
    scene.play(animation)
    scene.play(animation, rate_func=lambda t: 1 - t)
    np.testing.assert_allclose(lengths(group), [0, 0], atol=1e-9)


def test_continues_from_the_state_at_its_turn(dry_run):
    dot = Dot()
    scene = Scene()
    scene.add(dot)
    scene.play(dot.animate().shift(DOWN), Create(dot), lag_ratio=1)
    np.testing.assert_allclose(dot.get_center(), DOWN, atol=1e-9)


def test_does_not_add_the_mobject(dry_run):
    scene = Scene()
    scene.play(Create(Square()))
    assert scene.mobjects == []


@pytest.mark.parametrize("make", [Mobject, VGroup, Group])
def test_plays_mobjects_without_points(dry_run, make):
    Scene().play(Create(make()))


@pytest.mark.parametrize(
    "wrong",
    [
        42,
        Wait(),
        ImageMobject(np.zeros((2, 2, 4), np.uint8)),
        Group(Circle(), ImageMobject(np.zeros((2, 2, 4), np.uint8))),
    ],
)
def test_rejects_what_cannot_be_drawn(wrong):
    with pytest.raises(TypeError, match="^Create "):
        Create(wrong)


def test_is_an_animation_group():
    assert isinstance(Create(Square()), AnimationGroup)
