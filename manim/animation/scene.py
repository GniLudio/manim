from manim.animation.functions import ApplyFunctionOnce
from manim.mobject.mobject import Mobject
from manim.scene.scene import Scene

__all__ = [
    "Add",
    "Remove",
]


class Add(ApplyFunctionOnce):
    def __init__(self, mobject: Mobject, scene: Scene) -> None:
        super().__init__(self._apply)
        self.mobject = mobject
        self.scene = scene

    def _apply(self) -> None:
        self.scene.add(self.mobject)


class Remove(ApplyFunctionOnce):
    def __init__(self, mobject: Mobject, scene: Scene) -> None:
        super().__init__(self._apply)
        self.mobject = mobject
        self.scene = scene

    def _apply(self) -> None:
        self.scene.remove(self.mobject)
