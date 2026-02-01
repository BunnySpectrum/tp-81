from __future__ import annotations

import bpy
import dataclasses
import enum


class BlenderAxis(enum.Enum):
    X = 0
    Y = 1
    Z = 2

    @classmethod
    def from_string(cls, value: str) -> BlenderAxis:
        value = value.lower()
        if value == 'x':
            return BlenderAxis.X
        elif value == 'y':
            return BlenderAxis.Y
        elif value == 'z':
            return BlenderAxis.Z
        else:
            raise ValueError(f'Unknown conversion to BlenderAxis: {value}')


@dataclasses.dataclass(frozen=True)
class BlenderLocation:
    """A tuple of X, Y, Z coordinates"""
    x: float
    y: float
    z: float

    @classmethod
    def from_object(cls, object: 'bpy.types.Object'):
        return cls(*object.location)

    def translate(self, x: float, y: float, z: float) -> 'BlenderLocation':
        """Return a new object moved by the specified amount."""
        return BlenderLocation(x=self.x+x, y=self.y+y, z=self.z+z)

    def to_object_location(self) -> tuple[float, float, float]:
        return (self.x, self.y, self.z)


class _BlenderPart:
    def __init__(self, object: 'bpy.types.Object'):
        self._object = object

    def translate(self, x: float, y: float, z: float, frames: int):
        location = BlenderLocation.from_object(self._object)
        new_location = location.translate(x=x, y=y, z=z)
        
        self._object.location = new_location.to_object_location()
        self._object.keyframe_insert(data_path='location', frame=frames)
    
    def translate_set(self, actions: list[tuple[BlenderAxis, float]], frames: int) -> 'BlenderLocation':
        amounts = {_: 0 for _ in BlenderAxis}

        for axis, distance in actions:
            amounts[axis] += distance

        return self.translate(*[amounts[_] for _ in BlenderAxis], frames=frames)


    def location(self) -> BlenderLocation:
        return BlenderLocation.from_object(self._object)




class Screw(_BlenderPart):
    def __init__(self, object: 'bpy.types.Object', thread_pitch: float, right_handed: bool):
        super().__init__(object)
        self._thread_pitch = thread_pitch
        self._right_handed = right_handed

    def screw(self, distance: float):
        pass

    def unscrew(self, distance: float):
        return self.screw(distance*-1)

