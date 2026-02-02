"""Model definitions for the TP-81 project."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Hashable

sys.path.insert(0, str(Path(__file__).parent))

import animation_spec

RENDERS = Path("renders")


class PcbScrew:
    def __init__(self, model_id: Hashable, obj_path: Path) -> None:
        self._spec = animation_spec.ModelFileSpec(
            alias=str(model_id),
            obj_path=obj_path,
        )

    def spec(self) -> animation_spec.ModelFileSpec:
        return self._spec

    def model_id(self) -> Hashable:
        return self._spec.alias

    def thread_pitch_mm(self) -> float:
        return 0.65

    def right_handed(self) -> bool:
        return True


class CaseScrew:
    def __init__(self, model_id: Hashable, obj_path: Path) -> None:
        self._spec = animation_spec.ModelFileSpec(
            alias=str(model_id),
            obj_path=obj_path,
        )

    def spec(self) -> animation_spec.ModelFileSpec:
        return self._spec

    def model_id(self) -> Hashable:
        return self._spec.alias

    def thread_pitch_mm(self) -> float:
        return 0.5

    def right_handed(self) -> bool:
        return True


def _model(name: str) -> animation_spec.ModelFileSpec:
    return animation_spec.ModelFileSpec(alias=name, obj_path=RENDERS / f"{name}.obj")


# ---- Screws ----

pcb_screw_a = PcbScrew(
    model_id="pcb-screw-a",
    obj_path=RENDERS / "pcb-screw.obj",
)


case_screw = CaseScrew(
    model_id="case-screw",
    obj_path=RENDERS / "case-screw.obj",
)

# ---- Gears ----

gear_cam = _model("gear-cam")
gear_compound = _model("gear-compound")
gear_double_clear = _model("gear-double-clear")
gear_end_small = _model("gear-end-small")
gear_triple = _model("gear-triple")
gear_with_notch = _model("gear-with-notch")

# ---- Shafts & axles ----

axle_1 = _model("axle-1")
drive_shaft = _model("drive-shaft")
roller = _model("roller")

# ---- Structural ----

bracket = _model("bracket")
circle_support = _model("circle-support")

# ---- Springs ----

spring_cmp = _model("spring-cmp")
spring_ext = _model("spring-ext")

# ---- Snap rings ----

snap_ring_large = _model("snap-ring-large")
snap_ring_small = _model("snap-ring-small")
