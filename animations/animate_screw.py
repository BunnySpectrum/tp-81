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

import sys
import argparse
import math
from pathlib import Path

# Add script directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

try:
    import bpy

    IN_BLENDER = True
except ImportError:
    IN_BLENDER = False
    print("Error: This script must be run from within Blender")
    print("Usage: blender --python animations/animate_screw.py")
    sys.exit(1)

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
    obj, z_travel: float, thread_pitch: float, total_frames: int, direction: str = "ccw"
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
    # Calculate total rotation needed
    # revolutions = z_travel / thread_pitch
    # For counter-clockwise rotation (unscrewing), rotation is positive around Z
    revolutions = z_travel / thread_pitch
    total_rotation_deg = revolutions * 360.0

    # Counter-clockwise is positive rotation around Z in Blender
    if direction == "cw":
        total_rotation_deg = -total_rotation_deg

    total_rotation_rad = math.radians(total_rotation_deg)

    print(f"  Z travel: {z_travel} mm")
    print(f"  Thread pitch: {thread_pitch} mm")
    print(f"  Revolutions: {revolutions:.2f}")
    print(f"  Total rotation: {total_rotation_deg:.1f} degrees ({direction})")

    # Store starting values
    start_z = obj.location.z
    start_rotation = obj.rotation_euler.z

    # Frame 1: Start position
    obj.location.z = start_z
    obj.rotation_euler.z = start_rotation
    obj.keyframe_insert(data_path="location", frame=1)
    obj.keyframe_insert(data_path="rotation_euler", frame=1)

    # Final frame: End position
    obj.location.z = start_z + z_travel
    obj.rotation_euler.z = start_rotation + total_rotation_rad
    obj.keyframe_insert(data_path="location", frame=total_frames)
    obj.keyframe_insert(data_path="rotation_euler", frame=total_frames)

    # Set linear interpolation for constant speed
    if obj.animation_data and obj.animation_data.action:
        action = obj.animation_data.action
        fcurves = getattr(action, "fcurves", None) or getattr(action, "curves", None)
        if fcurves:
            for fcurve in fcurves:
                for keyframe in fcurve.keyframe_points:
                    keyframe.interpolation = "LINEAR"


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

    # Apply initial rotation if configured
    initial_rot = CONFIG.get("initial_rotation_deg")
    if initial_rot:
        screw_obj.rotation_euler.x = math.radians(initial_rot[0])
        screw_obj.rotation_euler.y = math.radians(initial_rot[1])
        screw_obj.rotation_euler.z = math.radians(initial_rot[2])
        print(f"  Applied initial rotation: {initial_rot} degrees")

    # Animate the screw
    print("\nAnimating screw...")
    animate_screw_threading(
        screw_obj,
        z_travel=args.travel,
        thread_pitch=args.pitch,
        total_frames=total_frames,
        direction="ccw",  # counter-clockwise as viewed from above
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
