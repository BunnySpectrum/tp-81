from __future__ import annotations

import dataclasses
import enum
import pathlib

import blender_utils
import bpy


class BlenderFileSpec:
    def __init__(self, obj_path: pathlib.Path):
        self._obj_path = obj_path

    def load(self) -> BlenderPart:
        objs = blender_utils.import_obj(
            self._obj_path,
            name=self._obj_path.stem,
            location=(0, 0, 0),
        )
        if len(objs) > 1:
            raise ValueError(f"OBJ file yielded multiple objects: {self._obj_path}")
        return BlenderPart(objs[0])


def build_demo_cube() -> BlenderPart:
    bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 0))
    obj = bpy.context.object
    obj.name = "DemoCube"
    return BlenderPart(obj)


class BlenderFactorySpec:
    def __init__(self, factory: callable[[], BlenderPart]):
        self._factory = factory

    def load(self) -> BlenderPart:
        return self._factory()


class BlenderAxis(enum.Enum):
    X = 0
    Y = 1
    Z = 2

    @classmethod
    def from_string(cls, value: str) -> BlenderAxis:
        value = value.lower()
        if value == "x":
            return BlenderAxis.X
        elif value == "y":
            return BlenderAxis.Y
        elif value == "z":
            return BlenderAxis.Z
        else:
            raise ValueError(f"Unknown conversion to BlenderAxis: {value}")


@dataclasses.dataclass(frozen=True)
class BlenderLocation:
    """A tuple of X, Y, Z coordinates"""

    x: float
    y: float
    z: float

    @classmethod
    def from_object(cls, object: "bpy.types.Object"):
        return cls(*object.location)

    def translate(self, x: float, y: float, z: float) -> "BlenderLocation":
        """Return a new object moved by the specified amount."""
        return BlenderLocation(x=self.x + x, y=self.y + y, z=self.z + z)

    def to_object_location(self) -> tuple[float, float, float]:
        return (self.x, self.y, self.z)


class BlenderPart:
    @classmethod
    def from_file_spec(cls) -> "BlenderPart":
        pass

    def __init__(self, object: "bpy.types.Object"):
        self._object = object

    def location(self) -> BlenderLocation:
        return BlenderLocation.from_object(self._object)

    def translate(self, x: float, y: float, z: float, frames: int):
        location = BlenderLocation.from_object(self._object)
        new_location = location.translate(x=x, y=y, z=z)

        self._object.location = new_location.to_object_location()
        self._object.keyframe_insert(data_path="location", frame=frames)

    def translate_set(
        self, actions: list[tuple[BlenderAxis, float]], frames: int
    ) -> "BlenderLocation":
        amounts = {_: 0 for _ in BlenderAxis}

        for axis, distance in actions:
            amounts[axis] += distance

        return self.translate(*[amounts[_] for _ in BlenderAxis], frames=frames)

    def screw(self, distance: float, thread_pitch_mm: float, right_handed: bool):
        pass
