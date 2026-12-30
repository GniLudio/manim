from collections.abc import Callable
from typing import Any

from manim.animation.animation import Animation

__all__ = [
    "ApplyFunctionOnce",
    "ApplyFunctionConstantly",
    "ApplyAlphaFunctionOnce",
    "ApplyAlphaFunctionConstantly",
]


class ApplyFunctionOnce(Animation):
    def __init__(self, function: Callable[[], Any]) -> None:
        super().__init__()
        self.function = function

    def begin(self) -> None:
        self._applied = False

    def interpolate(self, alpha: float) -> None:
        if self._applied:
            return
        self.function()
        self._applied = True

    def finish(self) -> None:
        del self._applied


class ApplyFunctionConstantly(Animation):
    def __init__(self, function: Callable[[], Any]) -> None:
        super().__init__()
        self.function = function

    def interpolate(self, alpha: float) -> None:
        self.function()


class ApplyAlphaFunctionOnce(Animation):
    def __init__(self, function: Callable[[float], Any]) -> None:
        super().__init__()
        self.function = function

    def begin(self) -> None:
        self._applied = False

    def interpolate(self, alpha: float) -> None:
        if self._applied:
            return
        self.function(alpha)
        self._applied = True

    def finish(self) -> None:
        del self._applied


class ApplyAlphaFunctionConstantly(Animation):
    def __init__(self, function: Callable[[float], Any]) -> None:
        super().__init__()
        self.function = function

    def interpolate(self, alpha: float) -> None:
        self.function(alpha)
