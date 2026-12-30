from __future__ import annotations

import numpy as np
import pytest

from manim.animation.animation import Animation, Wait
from manim.animation.composition import AnimationGroup, Succession
from manim.animation.transform import Transform
from manim.constants import DOWN, RIGHT, UP
from manim.manager import Manager
from manim.mobject.geometry.arc import Circle, Dot
from manim.mobject.geometry.polygram import Square
from manim.scene.scene import Scene
from manim.utils.rate_functions import linear, there_and_back


class RecordingAnimation(Animation):
    """Remember the progress, and how often the animation began and finished."""

    def __init__(self):
        super().__init__()
        self.alpha = None
        self.begun = 0
        self.finished = 0

    def begin(self):
        self.begun += 1

    def interpolate(self, alpha):
        self.alpha = alpha

    def finish(self):
        self.finished += 1


def test_succession_timing():
    """Test timing of animations played one after another."""
    first, second = RecordingAnimation(), RecordingAnimation()
    group = AnimationGroup(first, second, lag_ratio=1)
    group.begin()
    group.interpolate(0)
    assert first.alpha == 0
    # The second animation only begins when the first one is over.
    group.interpolate(0.25)
    assert first.alpha == pytest.approx(0.5)
    assert second.begun == 0
    group.interpolate(0.75)
    assert first.alpha == 1
    assert second.begun == 1
    assert second.alpha == pytest.approx(0.5)
    group.interpolate(1)
    assert first.alpha == 1
    assert second.alpha == 1


def test_succession_in_succession_timing():
    """Test timing of nested groups."""
    first, second, third = (RecordingAnimation() for _ in range(3))
    nested_group = AnimationGroup(second, third, lag_ratio=1)
    group = AnimationGroup(first, nested_group, lag_ratio=1)
    group.begin()
    group.interpolate(0.25)
    assert first.alpha == pytest.approx(0.5)
    assert second.begun == 0
    # The nested group starts at 50% of the total run time, its second animation at 75%.
    group.interpolate(0.625)
    assert first.alpha == 1
    assert second.alpha == pytest.approx(0.5)
    assert third.begun == 0
    group.interpolate(0.875)
    assert second.alpha == 1
    assert third.alpha == pytest.approx(0.5)
    group.interpolate(1)
    assert third.alpha == 1


@pytest.mark.parametrize(
    ("lag_ratio", "expected"),
    [
        (0, [(0, 1), (0, 1), (0, 1)]),
        (0.5, [(0, 0.5), (0.25, 0.75), (0.5, 1)]),
        (1, [(0, 1 / 3), (1 / 3, 2 / 3), (2 / 3, 1)]),
    ],
)
def test_animationgroup_lag_ratio(lag_ratio, expected):
    group = AnimationGroup(Wait(), Wait(), Wait(), lag_ratio=lag_ratio)
    group.begin()
    np.testing.assert_allclose(group._timings, expected)


@pytest.mark.parametrize(
    ("lag_ratio", "durations", "expected"),
    [
        (0, [1, 2, 4], [(0, 0.25), (0, 0.5), (0, 1)]),
        (0.5, [2, 4, 1], [(0, 0.4), (0.2, 1), (0.6, 0.8)]),
        (1, [1, 2, 1], [(0, 0.25), (0.25, 0.75), (0.75, 1)]),
        (1, [1, 0, 1], [(0, 0.5), (0.5, 0.5), (0.5, 1)]),
        # Only their relation to each other matters.
        (1, [10, 20, 10], [(0, 0.25), (0.25, 0.75), (0.75, 1)]),
    ],
)
def test_animationgroup_durations(lag_ratio, durations, expected):
    group = AnimationGroup(
        Wait(), Wait(), Wait(), lag_ratio=lag_ratio, durations=durations
    )
    group.begin()
    np.testing.assert_allclose(group._timings, expected)


@pytest.mark.parametrize(
    ("durations", "message"),
    [
        ([1], "1 durations for 2 animations"),
        ([1, 2, 3], "3 durations for 2 animations"),
        ([1, -1], "cannot be negative"),
        ([0, 0], "greater than 0"),
    ],
)
def test_wrong_durations_fail(durations, message):
    with pytest.raises(ValueError, match=message):
        AnimationGroup(Wait(), Wait(), durations=durations).begin()


@pytest.mark.parametrize("duration", [0, 0.001])
def test_succession_plays_animations_shorter_than_a_frame(dry_run, duration):
    animations = [RecordingAnimation() for _ in range(3)]
    Scene().play(Succession(*animations, durations=[1, duration, 2]), rate_func=linear)
    assert [animation.alpha for animation in animations] == [1, 1, 1]
    assert [animation.begun for animation in animations] == [1, 1, 1]
    assert [animation.finished for animation in animations] == [1, 1, 1]


def test_animationgroup_undoes_animations_backwards():
    dot = Dot()
    group = AnimationGroup(
        Transform(dot, Dot(RIGHT)), Transform(dot, Dot(RIGHT + UP)), lag_ratio=1
    )
    group.begin()
    for alpha, position in [
        (0, 0 * RIGHT),
        (0.5, RIGHT),
        (1, RIGHT + UP),
        (0.25, 0.5 * RIGHT),
        (0, 0 * RIGHT),
    ]:
        group.interpolate(alpha)
        np.testing.assert_allclose(dot.get_center(), position, atol=1e-9)


def record_calls(count):
    """Animations that write their index and progress to a common list."""
    calls = []

    class LoggingAnimation(Animation):
        def __init__(self, index):
            super().__init__()
            self.index = index

        def interpolate(self, alpha):
            calls.append((self.index, alpha))

    return [LoggingAnimation(index) for index in range(count)], calls


def test_animationgroup_does_not_skip_animations_when_alpha_jumps():
    animations, calls = record_calls(4)
    group = AnimationGroup(*animations, lag_ratio=1)
    group.begin()
    group.interpolate(0)
    calls.clear()
    group.interpolate(0.875)
    assert calls == [(0, 1), (1, 1), (2, 1), (3, 0.5)]
    calls.clear()
    group.interpolate(0.125)
    assert calls == [(3, 0), (2, 0), (1, 0), (0, 0.5)]


def test_animationgroup_does_not_skip_nested_animations_when_alpha_jumps():
    animations, calls = record_calls(4)
    nested_group = AnimationGroup(*animations[1:3], lag_ratio=1)
    group = AnimationGroup(animations[0], nested_group, animations[3], lag_ratio=1)
    group.begin()
    group.interpolate(0)
    calls.clear()
    group.interpolate(1)
    assert calls == [(0, 1), (1, 1), (2, 1), (3, 1)]
    calls.clear()
    group.interpolate(0)
    assert calls == [(3, 0), (2, 0), (1, 0), (0, 0)]


def test_animationgroup_leaves_animations_out_of_reach_alone():
    animations, calls = record_calls(4)
    group = AnimationGroup(*animations, lag_ratio=1)
    group.begin()
    group.interpolate(0.375)
    calls.clear()
    group.interpolate(0.625)
    assert calls == [(1, 1), (2, 0.5)]


def test_animationbuilder_in_group():
    wait = Wait()
    group = AnimationGroup(Square().animate().shift(DOWN).scale(2), wait)
    assert isinstance(group.animations[0], Transform)
    assert group.animations[1] is wait


@pytest.mark.parametrize("wrong", [Square(), 42, [Wait()], (Wait(),), iter([Wait()])])
def test_animationgroup_rejects_other_arguments(wrong):
    with pytest.raises(TypeError, match="animations or animation builders"):
        AnimationGroup(wrong)


def test_empty_animation_group_fails():
    with pytest.raises(ValueError, match="at least one animation"):
        AnimationGroup().begin()


def test_negative_lag_ratio_fails():
    with pytest.raises(ValueError, match="cannot be negative"):
        AnimationGroup(Wait(), lag_ratio=-0.5).begin()


@pytest.mark.parametrize("rate_func", [linear, there_and_back, lambda t: t / 4])
def test_animationgroup_begins_and_finishes_each_animation_once(dry_run, rate_func):
    """Also those that the rate function never reaches."""
    animations = [RecordingAnimation() for _ in range(3)]
    Scene().play(AnimationGroup(*animations, lag_ratio=1), rate_func=rate_func)
    assert [animation.begun for animation in animations] == [1, 1, 1]
    assert [animation.finished for animation in animations] == [1, 1, 1]


@pytest.fixture
def played(monkeypatch):
    """The animations that scenes pass to their managers."""
    animations = []
    play = Manager.play

    def record(manager, animation, **kwargs):
        animations.append(animation)
        play(manager, animation, **kwargs)

    monkeypatch.setattr(Manager, "play", record)
    return animations


def test_play_groups_several_animations(dry_run, played):
    square, circle = Square(), Circle()
    scene = Scene()
    scene.add(square, circle)
    scene.play(square.animate().shift(UP), circle.animate().shift(DOWN), run_time=2)
    [animation] = played
    assert isinstance(animation, AnimationGroup)
    assert scene.time == pytest.approx(2)
    np.testing.assert_allclose(square.get_center(), UP, atol=1e-9)
    np.testing.assert_allclose(circle.get_center(), DOWN, atol=1e-9)


def test_play_passes_lag_ratio_to_the_group(dry_run, played):
    dot = Dot()
    scene = Scene()
    scene.add(dot)
    scene.play(Transform(dot, Dot(RIGHT)), Transform(dot, Dot(UP)), lag_ratio=1)
    [animation] = played
    assert animation.lag_ratio == 1
    np.testing.assert_allclose(dot.get_center(), UP, atol=1e-9)


def test_play_does_not_group_a_single_animation(dry_run, played):
    """A single Wait can end the play early."""
    wait = Wait(stop_condition=lambda: True)
    scene = Scene()
    scene.play(wait)
    assert played == [wait]
    assert scene.time < 1


def test_play_rejects_no_animations_and_other_arguments(dry_run):
    scene = Scene()
    with pytest.raises(ValueError, match="at least one animation"):
        scene.play()
    with pytest.raises(TypeError, match="animation builder"):
        scene.play(Wait(), [Wait()])
