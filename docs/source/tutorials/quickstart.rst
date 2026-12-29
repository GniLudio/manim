==========
Quickstart
==========

.. note::

  Before proceeding, install Manim and make sure it is running properly by
  following the steps in :doc:`../installation`. For
  information on using Manim with Jupyterlab or Jupyter notebook, go to the
  documentation for the
  :meth:`IPython magic command <manim.utils.ipython_magic.ManimMagic.manim>`,
  ``%%manim``.


.. important::

  If you installed Manim in the recommended way, using the
  Python management tool ``uv``, then you either need to make sure the corresponding
  virtual environment is activated (follow the instructions printed on running ``uv venv``),
  or you need to remember to prefix the ``manim`` command in the console with ``uv run``;
  that is, ``uv run manim ...``.

Overview
********

This quickstart guide will lead you through creating a sample project using Manim: an animation
engine for precise programmatic animations.

First, you will use a command line
interface to create a ``Scene``, the class through which Manim generates videos.
In the ``Scene`` you will draw a circle. Then you will add another ``Scene`` showing
a spinning square. This will be your introduction to Manim's animation ability.
Afterwards, you will position multiple mathematical objects (``Mobject``\s).


Starting a new project
**********************

Start by creating a new folder::

   manim init project my-project --default

The ``my-project`` folder is the root folder for your project. It contains all the files that Manim needs to function,
as well as any output that your project produces.


Drawing a circle
****************

1. Open a text editor, such as Notepad. Open the file ``main.py`` in the ``my-project`` folder.
   It should look something like this:

   .. code-block:: python

     from manim import *


     class CreateCircle(Scene):
         def construct(self):
             circle = Circle()  # create a circle
             circle.set_fill(PINK, opacity=0.5)  # set the color and transparency
             self.add(circle)  # show the circle on screen


2. Open the command line, navigate to your project folder, and execute
   the following command:

   .. code-block:: bash

     manim -pql main.py CreateCircle

Manim will output rendering information, then create a PNG file, because this scene
has no animations. Your default image viewer will display the following image.

.. manim:: CreateCircle
   :hide_source:
   :save_last_frame:

   class CreateCircle(Scene):
       def construct(self):
           circle = Circle()                   # create a circle
           circle.set_fill(PINK, opacity=0.5)  # set the color and transparency
           self.add(circle)                    # show the circle on screen

If you see a pink circle, congratulations!
You just wrote your first Manim scene from scratch.

If you get an error
message instead, you do not see an image, or if it does not look like the
preceding image, it is likely that Manim has not been
installed correctly. Please refer to our :doc:`FAQ section </faq/index>`
for help with the most common issues.


***********
Explanation
***********

Let's go over the script you just executed line by line to see how Manim was
able to draw the circle.

The first line imports all of the contents of the library:

.. code-block:: python

   from manim import *

This is the recommended way of using Manim, as a single script often uses
multiple names from the Manim namespace. In your script, you imported and used
``Scene``, ``Circle`` and ``PINK``.

Now let's look at the next two lines:

.. code-block:: python

   class CreateCircle(Scene):
       def construct(self):
           [...]

Most of the time, the code for scripting an animation is entirely contained within
the :meth:`~.Scene.construct` method of a :class:`.Scene` class.
Inside :meth:`~.Scene.construct`, you can create objects, display them on screen, and animate them.

The next two lines create a circle and set its color and opacity:

.. code-block:: python

           circle = Circle()  # create a circle
           circle.set_fill(PINK, opacity=0.5)  # set the color and transparency

Finally, the last line uses :meth:`.Scene.add` to display the circle on your
screen:

.. code-block:: python

           self.add(circle)  # show the circle on screen

.. tip:: All animations must reside within the :meth:`~.Scene.construct` method of a
         class derived from :class:`.Scene`.  Other code, such as auxiliary
         or mathematical functions, may reside outside the class.


Animating a square
******************

With our circle complete, let's move on to something a little more complicated.
Manim's :class:`.Animation` class is currently a placeholder: playing it holds
the scene for a while without changing it.

1. Open ``main.py``, and add the following code snippet below the ``CreateCircle`` class:

.. code-block:: python

   class ShowSquare(Scene):
       def construct(self):
           square = Square()  # create a square
           square.set_fill(PINK, opacity=0.5)  # set color and transparency
           self.add(square)  # add the square to the scene
           self.play(Animation())  # show it for one second

2. Render ``ShowSquare`` by running the following command in the command line:

.. code-block:: bash

   manim -pql main.py ShowSquare

The following animation will render:

.. manim:: ShowSquare
   :hide_source:

   class ShowSquare(Scene):
       def construct(self):
           square = Square()  # create a square
           square.set_fill(PINK, opacity=0.5)  # set color and transparency
           self.add(square)  # add the square to the scene
           self.play(Animation())  # show it for one second

By default, an animation takes one second. Pass ``run_time`` to
:meth:`~.Scene.play` to change that.


Positioning ``Mobject``\s
*************************

Next, let's go over some basic techniques for positioning ``Mobject``\s.

1. Open ``main.py``, and add the following code snippet below the ``ShowSquare`` class:

.. code-block:: python

   class SquareAndCircle(Scene):
       def construct(self):
           circle = Circle()  # create a circle
           circle.set_fill(PINK, opacity=0.5)  # set the color and transparency

           square = Square()  # create a square
           square.set_fill(BLUE, opacity=0.5)  # set the color and transparency

           square.next_to(circle, RIGHT, buff=0.5)  # set the position
           self.add(circle, square)  # show the shapes on screen

2. Render ``SquareAndCircle`` by running the following command in the command line:

.. code-block:: bash

   manim -pql main.py SquareAndCircle

The following image will render:

.. manim:: SquareAndCircle2
   :hide_source:
   :save_last_frame:

   class SquareAndCircle2(Scene):
       def construct(self):
           circle = Circle()  # create a circle
           circle.set_fill(PINK, opacity=0.5)  # set the color and transparency

           square = Square() # create a square
           square.set_fill(BLUE, opacity=0.5) # set the color and transparency

           square.next_to(circle, RIGHT, buff=0.5) # set the position
           self.add(circle, square)  # show the shapes on screen

``next_to`` is a ``Mobject`` method for positioning ``Mobject``\s.

We first specified
the pink circle as the square's reference point by passing ``circle`` as the method's first argument.
The second argument is used to specify the direction the ``Mobject`` is placed relative to the reference point.
In this case, we set the direction to ``RIGHT``, telling Manim to position the square to the right of the circle.
Finally, ``buff=0.5`` applied a small distance buffer between the two objects.

Try changing ``RIGHT`` to ``LEFT``, ``UP``, or ``DOWN`` instead, and see how that changes the position of the square.

Using positioning methods, you can render a scene with multiple ``Mobject``\s,
setting their locations in the scene using coordinates or positioning them
relative to each other.

For more information on ``next_to`` and other positioning methods, check out the
list of :class:`.Mobject` methods in our reference manual.


************
You're done!
************

With a working installation of Manim and this sample project under your belt,
you're ready to start creating animations of your own.  To learn
more about what Manim is doing under the hood, move on to the next tutorial:
:doc:`output_and_config`.  For an overview of
Manim's features, as well as its configuration and other settings, check out the
other :doc:`Tutorials <../tutorials/index>`.  For a list of all available features, refer to the
:doc:`../reference` page.
