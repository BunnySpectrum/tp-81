"""
Declarative screw-removal animation.

Replicates the behaviour of animate_screw.py using AnimationSpec:
a screw rises in Z while rotating counter-clockwise at a rate
derived from its thread pitch.

Usage:
    bazel run //animations:screw_removal_spec

    # Headless (no GUI)
    bazel run //animations:screw_removal_spec -- --background
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import animation_spec
import tp_81_spec

# Configuration (mirrors animate_screw.py CONFIG)
BLEND_OUTPUT = Path("outputs/screw_animation.blend")
Z_TRAVEL_MM = 5.0


def build_spec(
    *,
    models: list[animation_spec.ModelFileSpec],
    steps: list[animation_spec.AnimationStep],
    output_path: Path = BLEND_OUTPUT,
    fps: int = 24,
) -> animation_spec.AnimationSpec:
    return animation_spec.AnimationSpec(
        scene=animation_spec.SceneConfig(
            fps=fps,
            output_path=output_path,
        ),
        models=models,
        steps=steps,
    )


# zzz wonder if I need this. or if I can just iterate over the steps
def _default_models() -> list[animation_spec.ModelFileSpec]:
    return [tp_81_spec.pcb_screw_a.spec()]


def _default_steps(
    *,
    z_travel_mm: float = Z_TRAVEL_MM,
    duration_seconds: int = 6,
) -> list[animation_spec.AnimationStep]:
    halfway = duration_seconds / 2.0

    return [
        # Unscrew: rise + spin over the first half
        *animation_spec.unscrew_steps(
            tp_81_spec.pcb_screw_a.model_id(),
            z_travel=z_travel_mm,
            thread_pitch=tp_81_spec.pcb_screw_a.thread_pitch_mm(),
            start_time=0.0,
            end_time=halfway,
            right_handed=tp_81_spec.pcb_screw_a.right_handed(),
        ),
        # Drift away over the second half
        animation_spec.TranslateStep(
            model_id=tp_81_spec.pcb_screw_a.model_id(),
            actions=[
                (animation_spec.Axis.X, z_travel_mm),
                (animation_spec.Axis.Y, z_travel_mm),
                (animation_spec.Axis.Z, z_travel_mm),
            ],
            time=duration_seconds,
        ),
    ]


if __name__ == "__main__":
    spec = build_spec(models=_default_models(), steps=_default_steps())
    animation_spec.execute_spec(spec)
