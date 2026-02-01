from __future__ import annotations

import dataclasses
import enum
import math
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


class BlenderObjectDataPaths(enum.Enum):
    ACTIVE_MATERIAL = "active_material"
    ACTIVE_MATERIAL_INDEX = "active_material_index"
    ACTIVE_SHAPE_KEY = "active_shape_key"
    ACTIVE_SHAPE_KEY_INDEX = "active_shape_key_index"
    ANIMATION_DATA = "animation_data"
    ANIMATION_VISUALIZATION = "animation_visualization"
    BOUND_BOX = "bound_box"
    COLLISION = "collision"
    COLOR = "color"
    CONSTRAINTS = "constraints"
    CYCLES = "cycles"
    DATA = "data"
    DELTA_LOCATION = "delta_location"
    DELTA_ROTATION_EULER = "delta_rotation_euler"
    DELTA_ROTATION_QUATERNION = "delta_rotation_quaternion"
    DELTA_SCALE = "delta_scale"
    DIMENSIONS = "dimensions"
    DISPLAY = "display"
    DISPLAY_BOUNDS_TYPE = "display_bounds_type"
    DISPLAY_TYPE = "display_type"
    EMPTY_DISPLAY_SIZE = "empty_display_size"
    EMPTY_DISPLAY_TYPE = "empty_display_type"
    EMPTY_IMAGE_DEPTH = "empty_image_depth"
    EMPTY_IMAGE_OFFSET = "empty_image_offset"
    EMPTY_IMAGE_SIDE = "empty_image_side"
    FACE_MAPS = "face_maps"
    FIELD = "field"
    GREASE_PENCIL_MODIFIERS = "grease_pencil_modifiers"
    HIDE_RENDER = "hide_render"
    HIDE_SELECT = "hide_select"
    HIDE_VIEWPORT = "hide_viewport"
    IMAGE_USER = "image_user"
    INSTANCE_COLLECTION = "instance_collection"
    INSTANCE_FACES_SCALE = "instance_faces_scale"
    INSTANCE_TYPE = "instance_type"
    IS_FROM_INSTANCER = "is_from_instancer"
    IS_FROM_SET = "is_from_set"
    IS_HOLDOUT = "is_holdout"
    IS_INSTANCER = "is_instancer"
    IS_SHADOW_CATCHER = "is_shadow_catcher"
    LINEART = "lineart"
    LOCATION = "location"
    LOCK_LOCATION = "lock_location"
    LOCK_ROTATION = "lock_rotation"
    LOCK_ROTATION_W = "lock_rotation_w"
    LOCK_ROTATIONS_4D = "lock_rotations_4d"
    LOCK_SCALE = "lock_scale"
    MATERIAL_SLOTS = "material_slots"
    MATRIX_BASIS = "matrix_basis"
    MATRIX_LOCAL = "matrix_local"
    MATRIX_PARENT_INVERSE = "matrix_parent_inverse"
    MATRIX_WORLD = "matrix_world"
    MODE = "mode"
    MODIFIERS = "modifiers"
    MOTION_PATH = "motion_path"
    PARENT = "parent"
    PARENT_BONE = "parent_bone"
    PARENT_TYPE = "parent_type"
    PARENT_VERTICES = "parent_vertices"
    PARTICLE_SYSTEMS = "particle_systems"
    PASS_INDEX = "pass_index"
    POSE = "pose"
    POSE_LIBRARY = "pose_library"
    PROXY = "proxy"
    PROXY_COLLECTION = "proxy_collection"
    RIGID_BODY = "rigid_body"
    RIGID_BODY_CONSTRAINT = "rigid_body_constraint"
    ROTATION_AXIS_ANGLE = "rotation_axis_angle"
    ROTATION_EULER = "rotation_euler"
    ROTATION_MODE = "rotation_mode"
    ROTATION_QUATERNION = "rotation_quaternion"
    SCALE = "scale"
    SHADER_EFFECTS = "shader_effects"
    SHOW_ALL_EDGES = "show_all_edges"
    SHOW_AXIS = "show_axis"
    SHOW_BOUNDS = "show_bounds"
    SHOW_EMPTY_IMAGE_ONLY_AXIS_ALIGNED = "show_empty_image_only_axis_aligned"
    SHOW_EMPTY_IMAGE_ORTHOGRAPHIC = "show_empty_image_orthographic"
    SHOW_EMPTY_IMAGE_PERSPECTIVE = "show_empty_image_perspective"
    SHOW_IN_FRONT = "show_in_front"
    SHOW_INSTANCER_FOR_RENDER = "show_instancer_for_render"
    SHOW_INSTANCER_FOR_VIEWPORT = "show_instancer_for_viewport"
    SHOW_NAME = "show_name"
    SHOW_ONLY_SHAPE_KEY = "show_only_shape_key"
    SHOW_TEXTURE_SPACE = "show_texture_space"
    SHOW_TRANSPARENT = "show_transparent"
    SHOW_WIRE = "show_wire"
    SOFT_BODY = "soft_body"
    TRACK_AXIS = "track_axis"
    TYPE = "type"
    UP_AXIS = "up_axis"
    USE_CAMERA_LOCK_PARENT = "use_camera_lock_parent"
    USE_DYNAMIC_TOPOLOGY_SCULPTING = "use_dynamic_topology_sculpting"
    USE_EMPTY_IMAGE_ALPHA = "use_empty_image_alpha"
    USE_GREASE_PENCIL_LIGHTS = "use_grease_pencil_lights"
    USE_INSTANCE_FACES_SCALE = "use_instance_faces_scale"
    USE_INSTANCE_VERTICES_ROTATION = "use_instance_vertices_rotation"
    USE_MESH_MIRROR_X = "use_mesh_mirror_x"
    USE_MESH_MIRROR_Y = "use_mesh_mirror_y"
    USE_MESH_MIRROR_Z = "use_mesh_mirror_z"
    USE_SHAPE_KEY_EDIT_MODE = "use_shape_key_edit_mode"
    VERTEX_GROUPS = "vertex_groups"
    VISIBLE_CAMERA = "visible_camera"
    VISIBLE_DIFFUSE = "visible_diffuse"
    VISIBLE_GLOSSY = "visible_glossy"
    VISIBLE_SHADOW = "visible_shadow"
    VISIBLE_TRANSMISSION = "visible_transmission"
    VISIBLE_VOLUME_SCATTER = "visible_volume_scatter"

    def __str__(self) -> str:
        return self.value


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

    def apply_to_object(self, object: "bpy.types.Object"):
        object.location = (self.x, self.y, self.z)


@dataclasses.dataclass(frozen=True)
class BlenderRotation:
    """A tuple of X, Y, Z angles in degrees"""

    x: float
    y: float
    z: float

    @classmethod
    def from_object(cls, object: "bpy.types.Object"):
        return cls(*object.rotation_euler)

    def rotate(self, x: float, y: float, z: float) -> "BlenderRotation":
        """Return a new object moved by the specified amount."""
        return BlenderRotation(
            x=self.x + math.radians(x),
            y=self.y + math.radians(y),
            z=self.z + math.radians(z),
        )

    def apply_to_object(self, object: "bpy.types.Object"):
        object.rotation_euler = (self.x, self.y, self.z)


class BlenderPart:
    def __init__(self, object: "bpy.types.Object"):
        self._object = object

    def location(self) -> BlenderLocation:
        return BlenderLocation.from_object(self._object)

    def set_location(self, location: BlenderLocation):
        location.apply_to_object(self._object)

    def set_rotation(self, rotation: BlenderRotation):
        rotation.apply_to_object(self._object)

    def rotation(self) -> BlenderRotation:
        return BlenderRotation.from_object(self._object)

    def translate(self, x: float, y: float, z: float, frames: int):
        location = BlenderLocation.from_object(self._object)
        new_location = location.translate(x=x, y=y, z=z)

        new_location.apply_to_object(self._object)
        self._object.keyframe_insert(
            data_path=str(BlenderObjectDataPaths.LOCATION),
            frame=frames,
        )

    def translate_stack(
        self,
        actions: list[tuple[BlenderAxis, float]],
        frames: int,
    ):
        amounts = {_: 0.0 for _ in BlenderAxis}

        for axis, distance in actions:
            amounts[axis] += distance

        return self.translate(*[amounts[_] for _ in BlenderAxis], frames=frames)

    def rotate(self, x: float, y: float, z: float, frames: int):
        """Units in degrees"""
        rotation = BlenderRotation.from_object(self._object)
        new_rotation = rotation.rotate(x=x, y=y, z=z)

        new_rotation.apply_to_object(self._object)
        self._object.keyframe_insert(
            data_path=str(BlenderObjectDataPaths.ROTATION_EULER),
            frame=frames,
        )

    def rotate_stack(
        self,
        actions: list[tuple[BlenderAxis, float]],
        frames: int,
    ):
        amounts = {_: 0.0 for _ in BlenderAxis}

        for axis, distance in actions:
            amounts[axis] += distance

        return self.rotate(*[amounts[_] for _ in BlenderAxis], frames=frames)

    def screw(self, distance: float, thread_pitch_mm: float, right_handed: bool):
        pass

    """
    # From old animate-back-and-forth
    # Smooth interpolation
    obj = part._object
    if obj.animation_data and obj.animation_data.action:
        action = obj.animation_data.action
        # Blender 5.0+ uses action.curves, older versions use action.fcurves
        fcurves = getattr(action, "fcurves", None) or getattr(action, "curves", None)
        if fcurves:
            for fcurve in fcurves:
                for kf in fcurve.keyframe_points:
                    kf.interpolation = "BEZIER"

    
    # From old animate_rotation 
    # Linear interpolation for constant speed rotation
    if obj.animation_data and obj.animation_data.action:
        action = obj.animation_data.action
        # Blender 5.0+ uses action.curves, older versions use action.fcurves
        fcurves = getattr(action, "fcurves", None) or getattr(action, "curves", None)
        if fcurves:
            for fcurve in fcurves:
                for keyframe in fcurve.keyframe_points:
                    keyframe.interpolation = "LINEAR"
    
    # from old animate-screw-threading
    # Set linear interpolation for constant speed
    # if obj.animation_data and obj.animation_data.action:
    #     action = obj.animation_data.action
    #     fcurves = getattr(action, "fcurves", None) or getattr(action, "curves", None)
    #     if fcurves:
    #         for fcurve in fcurves:
    #             for keyframe in fcurve.keyframe_points:
    #                 keyframe.interpolation = "LINEAR"
    
    """
