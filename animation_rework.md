# Animation Rework

## Primary Changes
* Animation Class
    * doesn't contain logic any more
    * removed all parameters
    * removed all methods except `begin`, `interpolate` and `finish`
* Animation Overrides
    * removed
* `Scene.play`
    * ensures calling the animation with at least `interpolate(0)` and `interpolate(1)`
    * uses `AnimationGroup` if multiple animations are passed
    * better separation of concerns between scene, manager and run loop
* `.animate` syntax
    * always requires `.animate()` now (isn't a property any more)
    * simpler/more straightforward implementation of `AnimationBuilder`
* `AnimationGroup`
    * better lag behaviour
    * sub-animations are delayed until they actually start
    * added a `apply_all_at_start` parameter
    * added a `durations` parameter (since animations don't have a run time any more)


## The Animation Class

|             What             |                                            Description                                            |
|:----------------------------:|:-------------------------------------------------------------------------------------------------:|
|         `__init__()`         |           doesn't have parameters any more<br/>derived classes can still add parameters           |
|          `begin()`           |                     should not apply changes - like calling `interpolate(0)`                      |
|     `interpolate(alpha)`     |                                                                                                   |
|          `finish()`          |                     should not apply changes - like calling `interpolate(1)`                      |
| `clean_up_from_scene(scene)` |       removed<br/>if an animation requires the scene, it should be through the constructor        |
|    `_setup_scene(scene)`     |       removed<br/>if an animation requires the scene, it should be through the constructor        |
|      all other methods       |                                              removed                                              |
|                              |                                                                                                   |
|          `mobject`           |                                derived classes can still add a it                                 |
|         `lag_ratio`          |                                 derived classes can still add it                                  |
|          `run_time`          |                                       moved to `Scene.play`                                       |
|         `rate_func`          | moved to `Scene.play`<br/>additionally, `ApplyRateFunction(animation, rate_function)` can be used |
|   `reverse_rate_function`    |                  use the `reverse` rate function or `Reverse` animation instead                   |
|            `name`            |                           override the `__str__` and `__repr__` instead                           |
|          `remover`           |                       use `Scene.remove` or the `Remove` animation instead                        |
|  `suspend_mobject_updating`  |               use `mobject.suspend_updating` and `mobject.resume_updating` instead                |
|         `introducer`         |                          use `Scene.add` or the `Add` animation instead                           |
|         `_on_finish`         |                                              removed                                              |
|        `use_override`        |                              use separate animation classes instead                               |



## The Animation System

## Rate Functions
