#!/usr/bin/env python3
"""
Pipeline: OpenSCAD → OBJ → Blender Animation

Exports OpenSCAD files to OBJ format (with MTL for colors/materials),
then imports them into Blender for animation.

Usage:
    bazel run //animations:animate_pipeline

    # With custom output path
    bazel run //animations:animate_pipeline -- --output /path/to/animation.blend

    # Headless (no GUI)
    bazel run //animations:animate_pipeline -- --background
"""

import argparse
import dataclasses
import sys
from pathlib import Path

import bpy

# Add script directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))
import blender_models
import blender_utils


# Configuration - modify these for your project
# CONFIG = {
#     "obj_output_dir": "renders",
#     "blend_output": "outputs/animation.blend",
#     # "render_output": "renders/frame_",
#     "fps": 24,
#     "duration_seconds": 2,
# }
@dataclasses.dataclass
class AnimationConfig:
    object_directory: Path
    output_directory: Path
    frames_per_second: int
    duration_seconds: int


# ============================================================================
# Blender-specific code (only runs inside Blender)
# ============================================================================
def animate_back_and_forth(
    part: blender_models.BlenderPart,
    axis: blender_models.BlenderAxis,
    distance: float = 10.0,
    total_frames: int = 48,
):
    part.translate(x=0, y=0, z=0, frames=1)
    part.translate_stack(actions=[(axis, distance)], frames=total_frames // 2)
    part.translate_stack(actions=[(axis, -distance)], frames=total_frames)


def animate_rotation(
    part: blender_models.BlenderPart,
    axis: blender_models.BlenderAxis,
    degrees: float = 360.0,
    total_frames: int = 48,
):
    part.rotate(x=0, y=0, z=0, frames=1)
    part.rotate_stack(actions=[(axis, degrees)], frames=total_frames)


def render_animation(output_path: Path | str, format: str = "PNG"):
    """Render the animation to image sequence or video."""

    output_path = Path(output_path)
    bpy.context.scene.render.filepath = str(output_path)

    if format == "PNG":
        bpy.context.scene.render.image_settings.file_format = "PNG"
    elif format == "MP4":
        bpy.context.scene.render.image_settings.file_format = "FFMPEG"
        bpy.context.scene.render.ffmpeg.format = "MPEG4"
        bpy.context.scene.render.ffmpeg.codec = "H264"

    bpy.ops.render.render(animation=True)
    print(f"Rendered animation to: {output_path}")


# ============================================================================
# Main execution
# ============================================================================


def run_in_blender(config: AnimationConfig):
    """Main function when running inside Blender."""

    print("\n" + "=" * 50)
    print("OpenSCAD → Blender Animation Pipeline")
    print("=" * 50 + "\n")

    # Setup scene
    total_frames = blender_utils.setup_blender_scene(
        fps=config.frames_per_second, duration_seconds=config.duration_seconds
    )
    # Get OBJ files from export directory
    obj_dir = Path(config.object_directory)
    obj_files = sorted(obj_dir.glob("*.obj")) if obj_dir.exists() else []

    if not obj_files:
        # Demo mode: create a simple cube if no OBJ files
        print("No OBJ files found. Creating demo cube...")
        spec = blender_models.BlenderFactorySpec(blender_models.build_demo_cube)
        part = spec.load()
        animate_back_and_forth(
            part,
            axis=blender_models.BlenderAxis.X,
            distance=5,
            total_frames=total_frames,
        )
    else:
        # Import and animate each OBJ
        print(f"Importing {len(obj_files)} OBJ file(s)...")
        for i, obj_file in enumerate(obj_files):
            spec = blender_models.BlenderFileSpec(obj_file)
            part = spec.load()
            part.set_location(blender_models.BlenderLocation(x=i * 15, y=0, z=0))

            print(f"  Imported: {obj_file.name}")

            # Example animation: first part moves, others rotate
            if i == 0:
                animate_back_and_forth(
                    part,
                    axis=blender_models.BlenderAxis.X,
                    distance=10,
                    total_frames=total_frames,
                )
            else:
                animate_rotation(
                    part,
                    axis=blender_models.BlenderAxis.Z,
                    degrees=360,
                    total_frames=total_frames,
                )

    # Add camera and lighting
    blender_utils.add_camera_and_light()

    # Save the blend file
    blender_utils.save_blend_file(config.output_directory)

    print("\nDone! Open the .blend file in Blender to preview.")
    print("Or render with: blender -b animation.blend -a")


def parse_args(argv: list[str]) -> AnimationConfig:
    """Parse command line arguments after '--'."""
    try:
        idx = argv.index("--")
        args = argv[idx + 1 :]
    except ValueError:
        args = []

    default = AnimationConfig(
        object_directory=Path("renders"),
        output_directory=Path("outputs/animation.blend"),
        frames_per_second=24,
        duration_seconds=2,
    )

    parser = argparse.ArgumentParser(
        description="OpenSCAD to Blender animation pipeline"
    )
    parser.add_argument(
        "--output",
        "-o",
        default=default.output_directory,
        help=f"Output .blend file (default: {default.output_directory})",
    )
    parser.add_argument(
        "--input-dir",
        "-i",
        default=default.object_directory,
        help=f"Directory containing OBJ files (default: {default.object_directory})",
    )
    parser.add_argument(
        "--fps",
        default=default.frames_per_second,
        help=f"Frames per second (default: {default.frames_per_second})",
    )
    parser.add_argument(
        "--duration_s",
        default=default.duration_seconds,
        help=f"Duration in seconds (default: {default.duration_seconds})",
    )
    inputs = parser.parse_args(args)

    config = AnimationConfig(
        object_directory=Path(inputs.input_dir),
        output_directory=Path(inputs.output),
        frames_per_second=inputs.fps,
        duration_seconds=inputs.duration_s,
    )

    return config


if __name__ == "__main__":
    config = parse_args(sys.argv)
    run_in_blender(config)
