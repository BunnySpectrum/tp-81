#!/usr/bin/env python3
"""
Blender utility functions for the animation pipeline.

These functions require Blender's bpy module and must be run from within Blender.
"""

from pathlib import Path

try:
    import bpy
    IN_BLENDER = True
except ImportError:
    IN_BLENDER = False


def import_obj(filepath: Path | str, name: str = None, location: tuple = None) -> list:
    """
    Import an OBJ file and return all imported objects.

    Uses before/after tracking to reliably capture all objects imported from
    the file, even if the OBJ contains multiple meshes.

    If a .mtl file exists alongside the .obj, materials/colors will be imported
    automatically by Blender.

    Args:
        filepath: Path to the .obj file
        name: Optional name for the imported object(s). If multiple objects
              are imported, they will be named "{name}_0", "{name}_1", etc.
        location: Optional (x, y, z) tuple to position the imported objects

    Returns:
        List of imported Blender objects (may be empty if import fails)
    """
    if not IN_BLENDER:
        raise RuntimeError("import_obj must be run from within Blender")

    filepath = Path(filepath)

    # Track objects before import
    before = set(bpy.data.objects)

    # Import OBJ (Blender 4.0+ uses wm.obj_import)
    bpy.ops.wm.obj_import(filepath=str(filepath))

    # Find newly imported objects
    after = set(bpy.data.objects)
    new_objects = list(after - before)

    # Rename if requested
    if name and new_objects:
        if len(new_objects) == 1:
            new_objects[0].name = name
        else:
            for i, obj in enumerate(new_objects):
                obj.name = f"{name}_{i}"

    # Set location if requested
    if location and new_objects:
        for obj in new_objects:
            obj.location = location

    return new_objects


def get_object_dimensions(obj) -> tuple:
    """
    Get the bounding box dimensions of an object.

    Args:
        obj: Blender object

    Returns:
        Tuple of (x, y, z) dimensions
    """
    return obj.dimensions.x, obj.dimensions.y, obj.dimensions.z


def add_camera_and_light(objects=None, yaw: float = 45.0):
    """
    Add a camera and sun light to the scene.

    If objects are provided, the camera is positioned to frame them all.
    Otherwise, uses sensible default positions.

    Args:
        objects: List of Blender objects to frame. If None, uses default position.
        yaw: Camera yaw angle in degrees (0=front view, 45=diagonal view)
    """
    import math

    if objects:
        # Calculate bounding box of all objects
        min_x = min(obj.location.x - obj.dimensions.x / 2 for obj in objects)
        max_x = max(obj.location.x + obj.dimensions.x / 2 for obj in objects)
        max_z = max(obj.dimensions.z for obj in objects)

        center_x = (min_x + max_x) / 2
        scene_width = max_x - min_x

        # Position camera to see all objects
        distance = max(scene_width, max_z) * 1.5
        camera_location = (center_x, -distance, distance * 0.6)
        light_location = (center_x, -distance / 2, distance)
    else:
        # Default positions for empty or unspecified scene
        distance = 20
        camera_location = (20, -20, 15)
        light_location = (10, -10, 20)

    # Add camera
    bpy.ops.object.camera_add(location=camera_location)
    camera = bpy.context.object
    camera.rotation_euler = (math.radians(60), 0, math.radians(yaw))
    bpy.context.scene.camera = camera

    # Add sun light
    bpy.ops.object.light_add(type='SUN', location=light_location)
    light = bpy.context.object
    light.data.energy = 2.0

    return camera, light


def save_blend_file(filepath: Path | str):
    """
    Save the current Blender scene to a .blend file.

    Args:
        filepath: Path to save the .blend file
    """
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(filepath))
    print(f"Saved: {filepath}")


def clear_scene():
    """Remove all objects from the scene."""
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()


def setup_blender_scene(fps: int = 24, duration_seconds: int = 2) -> int:
    """
    Initialize Blender scene with timeline settings.

    Args:
        fps: Frames per second
        duration_seconds: Animation duration in seconds

    Returns:
        Total number of frames
    """
    clear_scene()

    total_frames = fps * duration_seconds

    bpy.context.scene.render.fps = fps
    bpy.context.scene.frame_start = 1
    bpy.context.scene.frame_end = total_frames

    return total_frames
