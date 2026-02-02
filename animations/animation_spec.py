"""Declarative animation specification.

The top half of this module (dataclasses + Axis enum) is pure data with no
Blender imports, so it can be imported and tested anywhere.  The bottom half
(execute_spec) defers all Blender-dependent imports to runtime.
"""

from __future__ import annotations

import dataclasses
import enum
import math
import pathlib
from collections.abc import Hashable
from typing import Union

# ---------------------------------------------------------------------------
# Lightweight axis enum (mirrors BlenderAxis without importing bpy)
# ---------------------------------------------------------------------------


class Axis(enum.Enum):
    X = "x"
    Y = "y"
    Z = "z"


# ---------------------------------------------------------------------------
# Model declarations
# ---------------------------------------------------------------------------


@dataclasses.dataclass(frozen=True)
class ModelFileSpec:
    """A model to load from an OBJ file.

    ``alias`` is the key used by animation steps (via ``model_id``) to
    reference this model.
    """

    alias: Hashable
    obj_path: pathlib.Path


# ---------------------------------------------------------------------------
# Animation steps
# ---------------------------------------------------------------------------


@dataclasses.dataclass(frozen=True)
class TranslateStep:
    """Move a model **relative** to its current position and insert a keyframe.

    Each action is an ``(Axis, distance)`` pair.  Distances are additive —
    if the model is already at Z=2 and you pass ``(Axis.Z, 3)``, it ends
    up at Z=5.

    ``time`` is the keyframe time in seconds (rounded to 0.1 s).
    ``time=0.0`` maps to frame 1 (the first frame of the animation).

    ``model_id`` must match a ``ModelFileSpec.alias``.
    """

    model_id: Hashable
    actions: list[tuple[Axis, float]]
    time: float

    def __post_init__(self):
        object.__setattr__(self, "time", round(self.time, 1))


@dataclasses.dataclass(frozen=True)
class RotateStep:
    """Rotate a model **relative** to its current orientation and insert a keyframe.

    Each action is an ``(Axis, degrees)`` pair.  Values are additive —
    if the model is already rotated 10° around Z and you pass
    ``(Axis.Z, 90)``, it ends up at 100°.

    ``time`` is the keyframe time in seconds (rounded to 0.1 s).
    ``time=0.0`` maps to frame 1 (the first frame of the animation).

    ``model_id`` must match a ``ModelFileSpec.alias``.
    """

    model_id: Hashable
    actions: list[tuple[Axis, float]]
    time: float

    def __post_init__(self):
        object.__setattr__(self, "time", round(self.time, 1))


@dataclasses.dataclass(frozen=True)
class SetLocationStep:
    """Set a model's **absolute** position (no keyframe).

    Coordinates are in Blender units (typically millimetres for
    imported OBJ models).

    ``model_id`` must match a ``ModelFileSpec.alias``.
    """

    model_id: Hashable
    x: float
    y: float
    z: float


@dataclasses.dataclass(frozen=True)
class SetRotationStep:
    """Set a model's **absolute** orientation (no keyframe).

    Angles are in **degrees**.

    ``model_id`` must match a ``ModelFileSpec.alias``.
    """

    model_id: Hashable
    x: float
    y: float
    z: float


AnimationStep = Union[TranslateStep, RotateStep, SetLocationStep, SetRotationStep]


# ---------------------------------------------------------------------------
# Scene config + top-level spec
# ---------------------------------------------------------------------------


@dataclasses.dataclass(frozen=True)
class SceneConfig:
    fps: int = 24
    output_path: pathlib.Path = pathlib.Path("outputs/animation.blend")


@dataclasses.dataclass(frozen=True)
class AnimationSpec:
    scene: SceneConfig
    models: list[ModelFileSpec]
    steps: list[AnimationStep]

    @property
    def duration_seconds(self) -> float:
        """Derive duration from the latest step time."""
        max_time = 0.0
        for step in self.steps:
            if hasattr(step, "time"):  # zzz need better solution here
                max_time = max(max_time, step.time)
        return max_time


# ---------------------------------------------------------------------------
# Step helpers — reusable animation primitives
# ---------------------------------------------------------------------------


def unscrew_steps(
    model_id: Hashable,
    *,
    z_travel: float,
    thread_pitch: float,
    start_time: float = 0.0,
    end_time: float,
    right_handed: bool = True,
) -> list[AnimationStep]:
    """Generate steps for an unscrew animation (rise in Z while spinning).

    The model translates upward along Z while rotating around Z at a rate
    synchronised with the thread pitch: one full revolution per
    ``thread_pitch`` of vertical travel.

    Args:
        model_id: The ``ModelFileSpec.alias`` of the model to animate.
        z_travel: Total distance to move upward in Z.
        thread_pitch: Thread pitch — mm of travel per revolution.
        start_time: Keyframe time (seconds) for the start pose.
        end_time: Keyframe time (seconds) for the end pose.
        right_handed: If True the screw has right-handed threads
            (counter-clockwise rotation when unscrewing).

    Returns:
        A list of animation steps that can be concatenated with other steps.
    """
    revolutions = z_travel / thread_pitch
    total_rotation_deg = revolutions * 360.0
    if right_handed:
        # Unscrewing a right-handed thread → counter-clockwise → positive Z rotation
        pass
    else:
        total_rotation_deg = -total_rotation_deg

    return [
        # Start pose
        SetRotationStep(model_id=model_id, x=0, y=0, z=0),
        TranslateStep(model_id=model_id, actions=[(Axis.Z, 0)], time=start_time),
        RotateStep(model_id=model_id, actions=[(Axis.Z, 0)], time=start_time),
        # End pose
        TranslateStep(
            model_id=model_id,
            actions=[(Axis.Z, z_travel)],
            time=end_time,
        ),
        RotateStep(
            model_id=model_id,
            actions=[(Axis.Z, total_rotation_deg)],
            time=end_time,
        ),
    ]


# ---------------------------------------------------------------------------
# Executor (all Blender imports are deferred to here)
# ---------------------------------------------------------------------------

_AXIS_MAP: dict[Axis, str] = {
    Axis.X: "x",
    Axis.Y: "y",
    Axis.Z: "z",
}


def execute_spec(spec: AnimationSpec) -> None:
    """Drive an animation from a declarative *spec*.

    Imports ``blender_models`` and ``blender_utils`` at call time so
    this module stays importable outside of Blender.
    """
    import blender_models
    import blender_utils

    # Map Axis -> BlenderAxis once
    axis_map = {
        Axis.X: blender_models.BlenderAxis.X,
        Axis.Y: blender_models.BlenderAxis.Y,
        Axis.Z: blender_models.BlenderAxis.Z,
    }

    # 1. Setup scene
    blender_utils.setup_blender_scene(
        fps=spec.scene.fps,
        duration_seconds=int(spec.duration_seconds),
    )

    # 2. Load models
    parts: dict[Hashable, blender_models.BlenderPart] = {}
    for decl in spec.models:
        fs = blender_models.BlenderFileSpec(decl.obj_path)
        parts[decl.alias] = fs.load()

    fps = spec.scene.fps

    def _time_to_frame(t: float) -> int:
        return max(1, round(t * fps))

    # 3. Walk steps
    for step in spec.steps:
        if isinstance(step, TranslateStep):
            part = parts[step.model_id]
            bl_actions = [(axis_map[a], d) for a, d in step.actions]
            part.translate_stack(bl_actions, frames=_time_to_frame(step.time))

        elif isinstance(step, RotateStep):
            part = parts[step.model_id]
            bl_actions = [(axis_map[a], d) for a, d in step.actions]
            part.rotate_stack(bl_actions, frames=_time_to_frame(step.time))

        elif isinstance(step, SetLocationStep):
            part = parts[step.model_id]
            loc = blender_models.BlenderLocation(x=step.x, y=step.y, z=step.z)
            part.set_location(loc)

        elif isinstance(step, SetRotationStep):
            part = parts[step.model_id]
            rot = blender_models.BlenderRotation(
                x=math.radians(step.x),
                y=math.radians(step.y),
                z=math.radians(step.z),
            )
            part.set_rotation(rot)

        else:
            raise TypeError(f"Unknown animation step type: {type(step)}")

    # 4. Camera + light
    blender_utils.add_camera_and_light()

    # 5. Save
    blender_utils.save_blend_file(spec.scene.output_path)
