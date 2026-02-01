#!/usr/bin/env python3
"""
Load all OBJ models from a folder into a Blender scene.

OBJ files with accompanying .mtl files will have their colors/materials preserved.

Usage:
    bazel run //animations:load_models
    bazel run //animations:load_models -- --input-dir /path/to/models
    bazel run //animations:load_models -- --spacing 20
    bazel run //animations:load_models -- --output scene.blend

    # Headless (no GUI)
    bazel run //animations:load_models -- --background
"""

import sys
import argparse
from pathlib import Path

# Add script directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

try:
    import bpy

    IN_BLENDER = True
except ImportError:
    IN_BLENDER = False
    print("Error: This script must be run from within Blender")
    print("Usage: blender --python load_models.py")
    sys.exit(1)

import blender_utils


def parse_args():
    """Parse command line arguments after '--'."""
    # Find arguments after '--'
    try:
        idx = sys.argv.index("--")
        args = sys.argv[idx + 1 :]
    except ValueError:
        args = []

    parser = argparse.ArgumentParser(description="Load OBJ models into Blender")
    parser.add_argument(
        "--input-dir",
        "-i",
        default="./renders",
        help="Folder containing OBJ files (default: ./renders)",
    )
    parser.add_argument(
        "--spacing",
        "-s",
        type=float,
        default=0,
        help="Space between models in mm (default: auto-calculate from model size)",
    )
    parser.add_argument(
        "--output", "-o", default=None, help="Save resulting .blend file (optional)"
    )
    parser.add_argument(
        "--clear-scene",
        "-c",
        action="store_true",
        default=True,
        help="Clear existing objects from scene (default: True)",
    )

    return parser.parse_args(args)


def load_all_models(input_dir: Path | str, spacing: float = 0):
    """
    Load all OBJ files from a directory and arrange them in a row.

    Args:
        input_dir: Path to folder containing OBJ files
        spacing: Fixed spacing between models (0 = auto-calculate)

    Returns:
        List of imported objects
    """
    input_dir = Path(input_dir)

    if not input_dir.exists():
        print(f"Error: Directory '{input_dir}' does not exist")
        return []

    obj_files = sorted(input_dir.glob("*.obj"))

    if not obj_files:
        print(f"No .obj files found in '{input_dir}'")
        return []

    print(f"Found {len(obj_files)} OBJ file(s)")

    all_objects = []
    current_x = 0

    for obj_file in obj_files:
        # Check for accompanying .mtl file
        mtl_file = obj_file.with_suffix(".mtl")
        has_materials = mtl_file.exists()

        print(
            f"  Importing: {obj_file.name}"
            + (" (with materials)" if has_materials else "")
        )

        # Import the model
        objects = blender_utils.import_obj(obj_file, name=obj_file.stem)

        if not objects:
            continue

        # Calculate bounding box for all imported objects from this file
        max_width = 0
        for obj in objects:
            # Move object to current position
            obj.location.x += current_x

            # Track dimensions for spacing
            dims = blender_utils.get_object_dimensions(obj)
            max_width = max(max_width, dims[0])

        all_objects.extend(objects)

        # Calculate next position
        if spacing > 0:
            current_x += spacing
        else:
            # Auto-spacing: use object width plus 20% padding
            current_x += max_width * 1.2

    return all_objects


def main():
    args = parse_args()

    print("\n" + "=" * 50)
    print("Loading OBJ Models into Blender")
    print("=" * 50 + "\n")

    if args.clear_scene:
        print("Clearing scene...")
        blender_utils.clear_scene()

    # Load models
    objects = load_all_models(args.input_dir, args.spacing)

    if objects:
        print(f"\nImported {len(objects)} object(s)")

        # Add camera and lighting (yaw=0 for front view)
        blender_utils.add_camera_and_light(objects, yaw=0)

        # Save if output specified
        if args.output:
            blender_utils.save_blend_file(args.output)

        print("\nDone!")
    else:
        print("\nNo objects imported.")


if __name__ == "__main__":
    main()
