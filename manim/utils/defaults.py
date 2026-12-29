"""Changing the default values of a class's keyword arguments."""

from __future__ import annotations

from functools import partialmethod
from typing import Any, TypeVar

__all__ = ["settable_defaults"]

_ClassT = TypeVar("_ClassT", bound=type)


def settable_defaults(cls: _ClassT) -> _ClassT:
    """Class decorator that adds a ``set_default`` class method.

    ``set_default`` changes the default values of the keyword arguments with which a
    class is created. Subclasses inherit it, and each class has its own defaults.

    Examples
    --------

    ::

        >>> from manim import Square, GREEN
        >>> Square.set_default(color=GREEN, fill_opacity=0.25)
        >>> s = Square(); s.color, s.fill_opacity
        (ManimColor('#83C167'), 0.25)
        >>> Square.set_default()
        >>> s = Square(); s.color, s.fill_opacity
        (ManimColor('#FFFFFF'), 0.0)

    .. manim:: ChangedDefaultTextcolor
        :save_last_frame:

        config.background_color = WHITE

        class ChangedDefaultTextcolor(Scene):
            def construct(self):
                Text.set_default(color=BLACK)
                self.add(Text("Changing default values is easy!"))

                # we revert the colour back to the default to prevent a bug in the docs.
                Text.set_default(color=WHITE)

    """
    init_subclass = cls.__dict__.get("__init_subclass__")

    def __init_subclass__(subclass: Any, **kwargs: Any) -> None:
        if init_subclass is None:
            super(cls, subclass).__init_subclass__(**kwargs)
        else:
            init_subclass.__func__(subclass, **kwargs)
        # Remember the __init__ that set_default() restores.
        subclass._original__init__ = subclass.__init__

    def set_default(cls: Any, **kwargs: Any) -> None:
        """Sets the default values of keyword arguments.

        If this method is called without any additional keyword
        arguments, the original default values of the initialization
        method of this class are restored.

        See :func:`~.settable_defaults` for examples.

        Parameters
        ----------

        kwargs
            Passing any keyword argument will update the default
            values of the keyword arguments of the initialization
            function of this class.

        """
        if kwargs:
            cls.__init__ = partialmethod(cls.__init__, **kwargs)
        else:
            cls.__init__ = cls._original__init__

    for method in (__init_subclass__, set_default):
        method.__module__ = cls.__module__
        method.__qualname__ = f"{cls.__qualname__}.{method.__name__}"
        setattr(cls, method.__name__, classmethod(method))
    cls._original__init__ = cls.__init__  # type: ignore[attr-defined, misc]
    return cls
