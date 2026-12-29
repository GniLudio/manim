#######################
Manim's building blocks
#######################

This document explains the building blocks of manim and will give you all the
necessary tools to start producing your own videos.

Essentially, manim puts at your disposal three different concepts that you can
orchestrate together to produce mathematical animations: the
**mathematical object** (or **mobject** for short), the **animation**, and the
**scene**.  As we will see in the following sections, each of these three
concepts is implemented in manim as a separate class: the :class:`.Mobject`,
:class:`.Animation`, and :class:`.Scene` classes.

.. note:: It is recommended that you read the tutorials :doc:`quickstart` and
          :doc:`output_and_config` before reading this page.


********
Mobjects
********

Mobjects are the basic building blocks for all manim animations.  Each class
that derives from :class:`.Mobject` represents an object that can be displayed
on the screen.  For example, simple shapes such as :class:`.Circle`,
:class:`.Arrow`, and :class:`.Rectangle` are all mobjects.  More complicated
constructs such as :class:`.Axes`, :class:`.FunctionGraph`, or
:class:`.BarChart` are mobjects as well.

If you try to display an instance of :class:`.Mobject` on the screen, you will only
see an empty frame.  The reason is that the :class:`.Mobject` class is an
abstract base class of all other mobjects, i.e. it does not have any
pre-determined visual shape that can be displayed on the screen.  It is only the
skeleton of a thing that *could* be displayed.  Therefore, you will rarely need
to use plain instances of :class:`.Mobject`; instead, you will most likely
create instances of its derived classes.  One of these derived classes is
:class:`.VMobject`.  The ``V`` stands for Vectorized Mobject.  In essence, a
vmobject is a mobject that uses `vector graphics
<https://en.wikipedia.org/wiki/Vector_graphics>`_ to be displayed.  Most of
the time, you will be dealing with vmobjects, though we will continue to use
the term "mobject" to refer to the class of shapes that can be displayed on the
screen, as it is more general.

.. note:: Any object that can be displayed on the screen is a ``mobject``, even if
          it is not necessarily *mathematical* in nature.

.. tip:: To see examples of classes derived from :class:`.Mobject`, see the
         :mod:`.geometry` module.  Most of these are in fact derived from
         :class:`.VMobject` as well.


Creating and displaying mobjects
================================

As explained in :doc:`quickstart`, usually all of the code in a manim
script is put inside the :meth:`.Scene.construct` method of a :class:`.Scene` class.
To display a mobject on the screen, call the :meth:`~.Scene.add` method of the
containing :class:`.Scene`.  This is the principal way of displaying a mobject
on the screen when it is not being animated.  To remove a mobject from the
screen, simply call the :meth:`~.Scene.remove` method from the containing
:class:`.Scene`.

.. manim:: CreatingMobjects
    :save_last_frame:

    class CreatingMobjects(Scene):
        def construct(self):
            circle = Circle()
            self.add(circle)
            self.remove(circle)


Placing mobjects
================

Let's define a new :class:`.Scene` called ``Shapes`` and :meth:`~.Scene.add`
some mobjects to it.  This script generates a static picture that displays a
circle, a square, and a triangle:

.. manim:: Shapes
    :save_last_frame:

    class Shapes(Scene):
        def construct(self):
            circle = Circle()
            square = Square()
            triangle = Triangle()

            circle.shift(LEFT)
            square.shift(UP)
            triangle.shift(RIGHT)

            self.add(circle, square, triangle)

By default, mobjects are placed at the center of coordinates, or *origin*, when
they are first created.  They are also given some default colors.  Further, the
``Shapes`` scene places the mobjects by using the :meth:`.shift` method.  The
square is shifted one unit in the ``UP`` direction from the origin, while the
circle and triangle are shifted one unit ``LEFT`` and ``RIGHT``, respectively.

.. attention:: Unlike other graphics software, manim places the center of
               coordinates at the center of the screen.  The positive vertical
               direction is up, and the positive horizontal direction is right.
               See also the constants ``ORIGIN``, ``UP``, ``DOWN``, ``LEFT``,
               ``RIGHT``, and others, defined in the :mod:`.constants` module.

There are many other possible ways to place mobjects on the screen, for example
:meth:`.move_to`, :meth:`.next_to`, and :meth:`.align_to`.  The next scene
``MobjectPlacement`` uses all three.

.. manim:: MobjectPlacement
    :save_last_frame:

    class MobjectPlacement(Scene):
        def construct(self):
            circle = Circle()
            square = Square()
            triangle = Triangle()

            # place the circle two units left from the origin
            circle.move_to(LEFT * 2)
            # place the square to the left of the circle
            square.next_to(circle, LEFT)
            # align the left border of the triangle to the left border of the circle
            triangle.align_to(circle, LEFT)

            self.add(circle, square, triangle)

The :meth:`.move_to` method uses absolute units (measured relative to the
``ORIGIN``), while :meth:`.next_to` uses relative units (measured from the
mobject passed as the first argument).  :meth:`align_to` uses ``LEFT`` not as
measuring units but as a way to determine the border to use for alignment.  The
coordinates of the borders of a mobject are determined using an imaginary
bounding box around it.

.. tip:: Many methods in manim can be chained together.  For example the two
         lines

         .. code-block:: python

             square = Square()
             square.shift(LEFT)

         can be replaced by

         .. code-block:: python

             square = Square().shift(LEFT)

         Technically, this is possible because most methods calls return the modified mobject.


Styling mobjects
================

The following scene changes the default aesthetics of the mobjects.

.. manim:: MobjectStyling
    :save_last_frame:

    class MobjectStyling(Scene):
        def construct(self):
            circle = Circle().shift(LEFT)
            square = Square().shift(UP)
            triangle = Triangle().shift(RIGHT)

            circle.set_stroke(color=GREEN, width=20)
            square.set_fill(YELLOW, opacity=1.0)
            triangle.set_fill(PINK, opacity=0.5)

            self.add(circle, square, triangle)

This scene uses two of the main functions that change the visual style of a
mobject: :meth:`~.VMobject.set_stroke` and :meth:`~.VMobject.set_fill`.  The former
changes the visual style of the mobject's border while the latter changes the style of the
interior.  By default, most mobjects have a fully transparent interior so you
must specify the ``opacity`` parameter to display the color.  An
opacity of ``1.0`` means fully opaque, while ``0.0`` means fully transparent.

Only instances of :class:`.VMobject` implement :meth:`~.VMobject.set_stroke` and
:meth:`~.VMobject.set_fill`.  Instances of :class:`.Mobject` implement
:meth:`.~Mobject.set_color` instead.  The vast majority of pre-defined classes
are derived from :class:`.VMobject` so it is usually safe to assume that you
have access to :meth:`~.VMobject.set_stroke` and :meth:`~.VMobject.set_fill`.


Mobject on-screen order
=======================

The next scene is exactly the same as the ``MobjectStyling`` scene from the
previous section, except for exactly one line.

.. manim:: MobjectZOrder
    :save_last_frame:

    class MobjectZOrder(Scene):
        def construct(self):
            circle = Circle().shift(LEFT)
            square = Square().shift(UP)
            triangle = Triangle().shift(RIGHT)

            circle.set_stroke(color=GREEN, width=20)
            square.set_fill(YELLOW, opacity=1.0)
            triangle.set_fill(PINK, opacity=0.5)

            self.add(triangle, square, circle)

The only difference here (besides the scene name) is the order in which the
mobjects are added to the scene.  In ``MobjectStyling``, we added them as
``add(circle, square, triangle)``, whereas in ``MobjectZOrder`` we add them as
``add(triangle, square, circle)``.

As you can see, the order of the arguments of :meth:`~.Scene.add` determines
the order that the mobjects are displayed on the screen, with the left-most
arguments being put in the back.


**********
Animations
**********

At the heart of manim is animation.  Generally, you can add an animation to
your scene by calling the :meth:`~.Scene.play` method.

An animation changes something in the scene over time. :class:`.Animation` is the base
class: on its own, it changes nothing, which holds the scene for the duration of the
animation. :class:`.Create` draws a mobject, :class:`.Transform` turns one into another,
:class:`.AnimationGroup` plays several animations, and :class:`.Wait` holds the scene.

To play several animations at once, pass them all to :meth:`~.Scene.play`. They then
play as an :class:`.AnimationGroup`.

Playing an animation does not add mobjects to the scene; do that first with
:meth:`~.Scene.add`.

Animation run time
==================

By default, any animation passed to :meth:`~.Scene.play` lasts for exactly one second.
Use the :code:`run_time` argument to control the duration.

.. manim:: RunTime

    class RunTime(Scene):
        def construct(self):
            square = Square()
            self.add(square)
            self.play(Animation(), run_time=3)

Using coordinates of a mobject
==============================

Mobjects contain points that define their boundaries.
These points can be used to add other mobjects respectively to each other,
e.g. by methods like :meth:`~.Mobject.get_center` , :meth:`~.Mobject.get_top`
and :meth:`~.Mobject.get_start`. Here is an example of some important coordinates:

.. manim:: MobjectExample
    :save_last_frame:

    class MobjectExample(Scene):
        def construct(self):
            p1 = [-1,-1, 0]
            p2 = [ 1,-1, 0]
            p3 = [ 1, 1, 0]
            p4 = [-1, 1, 0]
            a  = Line(p1,p2).append_points(Line(p2,p3).points).append_points(Line(p3,p4).points)
            point_start  = a.get_start()
            point_end    = a.get_end()
            point_center = a.get_center()
            self.add(Text(f"a.get_start() = {np.round(point_start,2).tolist()}", font_size=24).to_edge(UR).set_color(YELLOW))
            self.add(Text(f"a.get_end() = {np.round(point_end,2).tolist()}", font_size=24).next_to(self.mobjects[-1],DOWN).set_color(RED))
            self.add(Text(f"a.get_center() = {np.round(point_center,2).tolist()}", font_size=24).next_to(self.mobjects[-1],DOWN).set_color(BLUE))

            self.add(Dot(a.get_start()).set_color(YELLOW).scale(2))
            self.add(Dot(a.get_end()).set_color(RED).scale(2))
            self.add(Dot(a.get_top()).set_color(GREEN_A).scale(2))
            self.add(Dot(a.get_bottom()).set_color(GREEN_D).scale(2))
            self.add(Dot(a.get_center()).set_color(BLUE).scale(2))
            self.add(Dot(a.point_from_proportion(0.5)).set_color(ORANGE).scale(2))
            self.add(*[Dot(x) for x in a.points])
            self.add(a)

******
Scenes
******

The :class:`.Scene` class is the connective tissue of manim.  Every mobject has
to be :meth:`added <.Scene.add>` to a scene to be displayed, or :meth:`removed
<.Scene.remove>` from it to cease being displayed.  Every animation has to be
:meth:`played <.Scene.play>` by a scene.  All of the code of your video must be contained in the :meth:`~.Scene.construct` method of
a class that derives from :class:`.Scene`.  Finally, a single file may contain
multiple :class:`.Scene` subclasses if multiple scenes are to be
rendered at the same time.
