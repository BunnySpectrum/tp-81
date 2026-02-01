#!/usr/bin/env python3
"""
Animate a screw rising and spinning based on thread pitch.

The screw moves up in Z while rotating counter-clockwise at a rate
calculated from the thread pitch: one full rotation per pitch distance.

Usage:
    bazel run //animations:animate_screw

    # With custom parameters
    bazel run //animations:animate_screw -- --pitch 0.5 --travel 10

    # Headless (no GUI)
    bazel run //animations:animate_screw -- --background
"""

import argparse
import math
import sys
from pathlib import Path

# Add script directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))
import blender_models
import blender_utils

# Configuration
CONFIG = {
    "model_path": "renders/pcb-screw.obj",
    "blend_output": "outputs/screw_animation.blend",
    "fps": 24,
    "duration_seconds": 6,
    "thread_pitch_mm": 0.65,  # mm per revolution (M3 coarse is 0.5mm)
    "z_travel_mm": 5.0,  # total Z travel distance
    "initial_rotation_deg": (
        0,
        0,
        0,
    ),  # (X, Y, Z) rotation in degrees applied after import
}


def parse_args():
    """Parse command line arguments after '--'."""
    try:
        idx = sys.argv.index("--")
        args = sys.argv[idx + 1 :]
    except ValueError:
        args = []

    parser = argparse.ArgumentParser(
        description="Animate screw with thread-based rotation"
    )
    parser.add_argument(
        "--model",
        "-m",
        default=CONFIG["model_path"],
        help=f"Path to screw OBJ file (default: {CONFIG['model_path']})",
    )
    parser.add_argument(
        "--pitch",
        "-p",
        type=float,
        default=CONFIG["thread_pitch_mm"],
        help=f"Thread pitch in mm (default: {CONFIG['thread_pitch_mm']})",
    )
    parser.add_argument(
        "--travel",
        "-t",
        type=float,
        default=CONFIG["z_travel_mm"],
        help=f"Z travel distance in mm (default: {CONFIG['z_travel_mm']})",
    )
    parser.add_argument(
        "--duration",
        "-d",
        type=float,
        default=CONFIG["duration_seconds"],
        help=f"Animation duration in seconds (default: {CONFIG['duration_seconds']})",
    )
    parser.add_argument(
        "--output",
        "-o",
        default=CONFIG["blend_output"],
        help=f"Output .blend file (default: {CONFIG['blend_output']})",
    )

    return parser.parse_args(args)


def animate_screw_threading(
    obj, z_travel: float, thread_pitch: float, total_frames: int, right_handed: bool
):
    """
    Animate a screw moving up in Z while rotating based on thread pitch.

    The rotation is synchronized with Z movement so that for every `thread_pitch`
    mm of vertical travel, the screw completes one full rotation.

    Args:
        obj: Blender object to animate
        z_travel: Total distance to move in Z (mm)
        thread_pitch: Thread pitch in mm (distance per revolution)
        total_frames: Total animation length in frames
        direction: "ccw" for counter-clockwise, "cw" for clockwise (when viewed from +Z)
    """

    part = blender_models.BlenderPart(obj)
    # Calculate total rotation needed
    # revolutions = z_travel / thread_pitch
    # For counter-clockwise rotation (unscrewing), rotation is positive around Z
    revolutions = z_travel / thread_pitch
    total_rotation_deg = revolutions * 360.0

    if not right_handed:
        total_rotation_deg = -total_rotation_deg

    # Store starting values
    part.set_rotation(blender_models.BlenderRotation(0, 0, 0))
    start_z = obj.location.z
    start_rotation = math.degrees(obj.rotation_euler.z)

    # Frame 1: Start position
    part.translate(x=0, y=0, z=start_z, frames=1)
    part.rotate(x=0, y=0, z=start_rotation, frames=1)

    # Final frame: End position
    part.translate(x=0, y=0, z=start_z + z_travel, frames=total_frames)
    part.rotate(x=0, y=0, z=start_rotation + total_rotation_deg, frames=total_frames)


def main():
    args = parse_args()

    print("\n" + "=" * 50)
    print("Screw Threading Animation")
    print("=" * 50 + "\n")

    # Setup scene
    total_frames = blender_utils.setup_blender_scene(
        fps=CONFIG["fps"], duration_seconds=args.duration
    )
    print(
        f"Scene: {CONFIG['fps']} fps, {total_frames} frames, {args.duration}s duration"
    )

    # Load the screw model
    model_path = Path(args.model)
    if not model_path.exists():
        raise FileNotFoundError(f"Model file not found: {model_path}")

    print(f"Loading model: {model_path}")
    imported_objects = blender_utils.import_obj(model_path, name="Screw")
    if not imported_objects:
        raise RuntimeError(f"Failed to import model: {model_path}")

    # Use the first imported object (or parent if there are multiple)
    screw_obj = imported_objects[0]
    print(f"  Imported: {screw_obj.name}")

    # Animate the screw
    print("\nAnimating screw...")
    animate_screw_threading(
        screw_obj,
        z_travel=args.travel,
        thread_pitch=args.pitch,
        total_frames=total_frames,
        right_handed=True,
    )

    # Add camera and lighting
    blender_utils.add_camera_and_light([screw_obj])

    # Save the blend file
    blender_utils.save_blend_file(args.output)

    print("\nDone!")
    print(f"  Open in Blender: blender {args.output}")
    print(f"  Render animation: blender -b {args.output} -a")


if __name__ == "__main__":
    main()
