#!/usr/bin/env python3
"""
Load all OBJ models from a folder into a Blender scene.

OBJ files with accompanying .mtl files will have their colors/materials preserved.

Usage:
    blender --python load_models.py
    blender --python load_models.py -- --input-dir /path/to/models
    blender --python load_models.py -- --spacing 20
    blender --background --python load_models.py -- --output scene.blend
"""

import sys
import argparse
from pathlib import Path

try:
    import bpy
    IN_BLENDER = True
except ImportError:
    IN_BLENDER = False
    print("Error: This script must be run from within Blender")
    print("Usage: blender --python load_models.py")
    sys.exit(1)


def parse_args():
    """Parse command line arguments after '--'."""
    # Find arguments after '--'
    try:
        idx = sys.argv.index("--")
        args = sys.argv[idx + 1:]
    except ValueError:
        args = []

    parser = argparse.ArgumentParser(description="Load OBJ models into Blender")
    parser.add_argument(
        "--input-dir", "-i",
        default="./renders",
        help="Folder containing OBJ files (default: ./renders)"
    )
    parser.add_argument(
        "--spacing", "-s",
        type=float,
        default=0,
        help="Space between models in mm (default: auto-calculate from model size)"
    )
    parser.add_argument(
        "--output", "-o",
        default=None,
        help="Save resulting .blend file (optional)"
    )
    parser.add_argument(
        "--clear-scene", "-c",
        action="store_true",
        default=True,
        help="Clear existing objects from scene (default: True)"
    )

    return parser.parse_args(args)


def clear_scene():
    """Remove all objects from the scene."""
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()


def get_object_dimensions(obj):
    """Get the bounding box dimensions of an object."""
    return obj.dimensions.x, obj.dimensions.y, obj.dimensions.z


def import_obj(filepath: str, name: str = None):
    """
    Import an OBJ file and return the imported object(s).

    If a .mtl file exists alongside the .obj, materials/colors will be imported.
    """
    # Track objects before import
    before = set(bpy.data.objects)

    # Import OBJ (Blender 4.0+ uses wm.obj_import)
    bpy.ops.wm.obj_import(filepath=filepath)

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

    return new_objects


def load_all_models(input_dir: str, spacing: float = 0):
    """
    Load all OBJ files from a directory and arrange them in a row.

    Args:
        input_dir: Path to folder containing OBJ files
        spacing: Fixed spacing between models (0 = auto-calculate)

    Returns:
        List of imported objects
    """
    input_path = Path(input_dir)

    if not input_path.exists():
        print(f"Error: Directory '{input_dir}' does not exist")
        return []

    obj_files = sorted(input_path.glob("*.obj"))

    if not obj_files:
        print(f"No .obj files found in '{input_dir}'")
        return []

    print(f"Found {len(obj_files)} OBJ file(s)")

    all_objects = []
    current_x = 0

    for obj_file in obj_files:
        # Check for accompanying .mtl file
        mtl_file = obj_file.with_suffix('.mtl')
        has_materials = mtl_file.exists()

        print(f"  Importing: {obj_file.name}" + (" (with materials)" if has_materials else ""))

        # Import the model
        objects = import_obj(str(obj_file), name=obj_file.stem)

        if not objects:
            continue

        # Calculate bounding box for all imported objects from this file
        max_width = 0
        for obj in objects:
            # Move object to current position
            obj.location.x += current_x

            # Track dimensions for spacing
            dims = get_object_dimensions(obj)
            max_width = max(max_width, dims[0])

        all_objects.extend(objects)

        # Calculate next position
        if spacing > 0:
            current_x += spacing
        else:
            # Auto-spacing: use object width plus 20% padding
            current_x += max_width * 1.2

    return all_objects


def add_camera_and_light(objects):
    """Add a camera and light that frames all objects."""
    import math

    if not objects:
        return

    # Calculate bounding box of all objects
    min_x = min(obj.location.x - obj.dimensions.x / 2 for obj in objects)
    max_x = max(obj.location.x + obj.dimensions.x / 2 for obj in objects)
    max_z = max(obj.dimensions.z for obj in objects)

    center_x = (min_x + max_x) / 2
    scene_width = max_x - min_x

    # Position camera to see all objects
    distance = max(scene_width, max_z) * 1.5
    bpy.ops.object.camera_add(
        location=(center_x, -distance, distance * 0.6)
    )
    camera = bpy.context.object
    camera.rotation_euler = (math.radians(60), 0, 0)
    bpy.context.scene.camera = camera

    # Add sun light
    bpy.ops.object.light_add(
        type='SUN',
        location=(center_x, -distance / 2, distance)
    )
    light = bpy.context.object
    light.data.energy = 2.0


def main():
    args = parse_args()

    print("\n" + "=" * 50)
    print("Loading OBJ Models into Blender")
    print("=" * 50 + "\n")

    if args.clear_scene:
        print("Clearing scene...")
        clear_scene()

    # Load models
    objects = load_all_models(args.input_dir, args.spacing)

    if objects:
        print(f"\nImported {len(objects)} object(s)")

        # Add camera and lighting
        add_camera_and_light(objects)

        # Save if output specified
        if args.output:
            bpy.ops.wm.save_as_mainfile(filepath=args.output)
            print(f"Saved: {args.output}")

        print("\nDone!")
    else:
        print("\nNo objects imported.")


if __name__ == "__main__":
    main()
