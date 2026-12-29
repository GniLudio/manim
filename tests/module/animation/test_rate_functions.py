from __future__ import annotations

import inspect

import numpy as np
import pytest

import manim
from manim import (
    RIGHT,
    Animation,
    ApplyRateFunction,
    Dot,
    EaseInQuad,
    EaseOutBack,
    Linear,
    NotQuiteThere,
    Reverse,
    RunningStart,
    Scene,
    Smooth,
    SquishRateFunc,
    ThereAndBack,
    ThereAndBackWithPause,
    Wiggle,
)
from manim.utils import rate_functions
from manim.utils.hashing import get_json

ALPHAS = np.linspace(0, 1, 21)
FACTORIES = {"not_quite_there", "squish_rate_func"}
RATE_FUNCTIONS = [
    name
    for name, function in inspect.getmembers(rate_functions, inspect.isfunction)
    if function.__module__ == rate_functions.__name__
    and name not in {"unit_interval", "zero"}
]


class RecordingAnimation(Animation):
    def __init__(self):
        super().__init__()
        self.alphas = []

    def interpolate(self, alpha):
        self.alphas.append(alpha)


def progress(make):
    """The progress of an animation, when what ``make`` returns for it is played."""
    recording = RecordingAnimation()
    animation = make(recording)
    animation.begin()
    for alpha in ALPHAS:
        animation.interpolate(alpha)
    animation.finish()
    return recording.alphas


def class_for(name):
    return getattr(manim, "".join(part.capitalize() for part in name.split("_")))


@pytest.mark.parametrize("name", RATE_FUNCTIONS)
def test_every_rate_function_has_an_animation(name):
    assert issubclass(class_for(name), ApplyRateFunction)


@pytest.mark.parametrize("name", sorted(set(RATE_FUNCTIONS) - FACTORIES))
def test_applies_the_rate_function(name):
    function = getattr(rate_functions, name)
    expected = [function(alpha) for alpha in ALPHAS]
    np.testing.assert_allclose(progress(class_for(name)), expected)


@pytest.mark.parametrize(
    ("make", "function"),
    [
        (
            lambda a: Smooth(a, inflection=5),
            lambda t: rate_functions.smooth(t, 5),
        ),
        (
            lambda a: ThereAndBackWithPause(a, pause_ratio=0.5),
            lambda t: rate_functions.there_and_back_with_pause(t, 0.5),
        ),
        (
            lambda a: RunningStart(a, pull_factor=-1),
            lambda t: rate_functions.running_start(t, -1),
        ),
        (NotQuiteThere, rate_functions.not_quite_there()),
        (
            lambda a: NotQuiteThere(a, rate_functions.linear, proportion=0.5),
            lambda t: 0.5 * t,
        ),
        (
            lambda a: SquishRateFunc(a, rate_functions.linear, a=0.2, b=0.4),
            rate_functions.squish_rate_func(rate_functions.linear, 0.2, 0.4),
        ),
    ],
)
def test_passes_parameters_to_the_rate_function(make, function):
    np.testing.assert_allclose(progress(make), [function(alpha) for alpha in ALPHAS])


def test_overshoot_is_not_cut_off():
    assert max(progress(EaseOutBack)) > 1
    assert min(progress(Wiggle)) < 0


def test_nested_rate_functions():
    expected = [(1 - alpha) ** 2 for alpha in ALPHAS]
    np.testing.assert_allclose(progress(lambda a: Reverse(EaseInQuad(a))), expected)


def test_parameters_change_the_cache_key():
    animation = Animation()
    keys = {get_json(Wiggle(animation, wiggles=wiggles)) for wiggles in (2, 3)}
    assert len(keys) == 2


def test_play_animations_with_different_rate_functions(dry_run):
    there, back = Dot(), Dot()
    scene = Scene()
    scene.add(there, back)
    scene.play(
        Linear(there.animate().shift(RIGHT)), ThereAndBack(back.animate().shift(RIGHT))
    )
    np.testing.assert_allclose(there.get_center(), RIGHT, atol=1e-9)
    np.testing.assert_allclose(back.get_center(), 0 * RIGHT, atol=1e-9)
