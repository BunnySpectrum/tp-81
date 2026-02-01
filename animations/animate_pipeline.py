#!/usr/bin/env python3
"""
Pipeline: OpenSCAD → OBJ → Blender Animation

Exports OpenSCAD files to OBJ format (with MTL for colors/materials),
then imports them into Blender for animation.

Usage:
    # With Blender GUI (for preview)
    blender --python animate_pipeline.py

    # Headless (for automation)
    blender --background --python animate_pipeline.py

    # With custom output directory
    blender --background --python animate_pipeline.py -- --output-dir /path/to/output
"""

import subprocess
import sys
import os
from pathlib import Path
import bpy

# Add script directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))
import blender_utils
import keyframe


# Configuration - modify these for your project
CONFIG = {
    "obj_output_dir": "renders",
    "blend_output": "outputs/animation.blend",
    "render_output": "renders/frame_",
    "fps": 24,
    "duration_seconds": 2,
}


# ============================================================================
# Blender-specific code (only runs inside Blender)
# ============================================================================
def animate_back_and_forth(obj,
                           axis: str, 
                           distance: float = 10.0, 
                           total_frames: int = 48):

    part = keyframe._BlenderPart(obj)
    axis = keyframe.BlenderAxis.from_string(axis)

    # Frame 1: Start position
    part.translate(x=0, y=0, z=0, frames=1)

    # Middle frame: Moved position
    part.translate_set(actions=[(axis, distance)], frames=total_frames // 2)

    # End frame: Back to start
    part.translate_set(actions=[(axis, -distance)], frames=total_frames)

    # Smooth interpolation
    # obj = part._object
    if obj.animation_data and obj.animation_data.action:
        action = obj.animation_data.action
        # Blender 5.0+ uses action.curves, older versions use action.fcurves
        fcurves = getattr(action, 'fcurves', None) or getattr(action, 'curves', None)
        if fcurves:
            for fcurve in fcurves:
                for kf in fcurve.keyframe_points:
                    kf.interpolation = 'BEZIER'

def _old_animate_back_and_forth(obj, axis: str = 'X', distance: float = 10.0, total_frames: int = 48):
    """
    Animate an object moving back and forth along an axis.

    Args:
        obj: Blender object to animate
        axis: 'X', 'Y', or 'Z'
        distance: How far to move
        total_frames: Total animation length
    """
    import bpy

    axis_index = {'X': 0, 'Y': 1, 'Z': 2}[axis.upper()]
    start_location = list(obj.location)

    # Frame 1: Start position
    obj.keyframe_insert(data_path="location", frame=1)

    # Middle frame: Moved position
    moved_location = start_location.copy()
    moved_location[axis_index] += distance
    obj.location = moved_location
    obj.keyframe_insert(data_path="location", frame=total_frames // 2)

    # End frame: Back to start
    obj.location = start_location
    obj.keyframe_insert(data_path="location", frame=total_frames)

    # Smooth interpolation
    if obj.animation_data and obj.animation_data.action:
        action = obj.animation_data.action
        # Blender 5.0+ uses action.curves, older versions use action.fcurves
        fcurves = getattr(action, 'fcurves', None) or getattr(action, 'curves', None)
        if fcurves:
            for fcurve in fcurves:
                for keyframe in fcurve.keyframe_points:
                    keyframe.interpolation = 'BEZIER'


def animate_rotation(obj, axis: str = 'Z', degrees: float = 360.0, total_frames: int = 48):
    """
    Animate an object rotating around an axis.

    Args:
        obj: Blender object to animate
        axis: 'X', 'Y', or 'Z'
        degrees: Total rotation in degrees
        total_frames: Total animation length
    """
    import bpy
    import math

    axis_index = {'X': 0, 'Y': 1, 'Z': 2}[axis.upper()]
    radians = math.radians(degrees)

    # Frame 1: Start rotation
    obj.keyframe_insert(data_path="rotation_euler", frame=1)

    # End frame: Rotated
    rotation = list(obj.rotation_euler)
    rotation[axis_index] += radians
    obj.rotation_euler = rotation
    obj.keyframe_insert(data_path="rotation_euler", frame=total_frames)

    # Linear interpolation for constant speed rotation
    if obj.animation_data and obj.animation_data.action:
        action = obj.animation_data.action
        # Blender 5.0+ uses action.curves, older versions use action.fcurves
        fcurves = getattr(action, 'fcurves', None) or getattr(action, 'curves', None)
        if fcurves:
            for fcurve in fcurves:
                for keyframe in fcurve.keyframe_points:
                    keyframe.interpolation = 'LINEAR'


def render_animation(output_path: Path | str, format: str = 'PNG'):
    """Render the animation to image sequence or video."""
    import bpy

    output_path = Path(output_path)
    bpy.context.scene.render.filepath = str(output_path)

    if format == 'PNG':
        bpy.context.scene.render.image_settings.file_format = 'PNG'
    elif format == 'MP4':
        bpy.context.scene.render.image_settings.file_format = 'FFMPEG'
        bpy.context.scene.render.ffmpeg.format = 'MPEG4'
        bpy.context.scene.render.ffmpeg.codec = 'H264'

    bpy.ops.render.render(animation=True)
    print(f"Rendered animation to: {output_path}")


# ============================================================================
# Main execution
# ============================================================================

def run_in_blender():
    """Main function when running inside Blender."""
    import bpy

    print("\n" + "="*50)
    print("OpenSCAD → Blender Animation Pipeline")
    print("="*50 + "\n")

    # Setup scene
    total_frames = blender_utils.setup_blender_scene(
        fps=CONFIG["fps"],
        duration_seconds=CONFIG["duration_seconds"]
    )
    print(f"Scene configured: {CONFIG['fps']} fps, {total_frames} frames")

    # Get OBJ files from export directory
    obj_dir = Path(CONFIG["obj_output_dir"])
    obj_files = sorted(obj_dir.glob("*.obj")) if obj_dir.exists() else []

    if not obj_files:
        # Demo mode: create a simple cube if no OBJ files
        print("No OBJ files found. Creating demo cube...")
        bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 0))
        obj = bpy.context.object
        obj.name = "DemoCube"
        animate_back_and_forth(obj, axis='X', distance=5, total_frames=total_frames)
    else:
        # Import and animate each OBJ
        print(f"Importing {len(obj_files)} OBJ file(s)...")
        for i, obj_file in enumerate(obj_files):
            imported_objs = blender_utils.import_obj(
                obj_file,
                name=obj_file.stem,
                location=(i * 15, 0, 0)  # Space them out
            )
            print(f"  Imported: {obj_file.name}")

            # Example animation: first part moves, others rotate
            for obj in imported_objs:
                if i == 0:
                    animate_back_and_forth(obj, axis='X', distance=10, total_frames=total_frames)
                else:
                    animate_rotation(obj, axis='Z', degrees=360, total_frames=total_frames)

    # Add camera and lighting
    blender_utils.add_camera_and_light()

    # Save the blend file
    blender_utils.save_blend_file(CONFIG["blend_output"])

    print("\nDone! Open the .blend file in Blender to preview.")
    print("Or render with: blender -b animation.blend -a")


def run_standalone():
    """Export SCAD files when running outside Blender."""
    print("Running in standalone mode (exporting SCAD files)...")

    if CONFIG["scad_files"]:
        obj_files = export_all_scad_files(
            CONFIG["scad_files"],
            CONFIG["obj_output_dir"]
        )
        print(f"\nExported {len(obj_files)} OBJ file(s)")
        print("Note: .mtl files with materials/colors are generated alongside .obj files")
        print("\nNext step: Run this script with Blender:")
        print(f"  blender --python {__file__}")
    else:
        print("No SCAD files configured in CONFIG['scad_files']")
        print("Add your .scad files to the list and run again.")


# Detect if running inside Blender
try:
    import bpy
    IN_BLENDER = True
except ImportError:
    IN_BLENDER = False


if __name__ == "__main__" or IN_BLENDER:
    if IN_BLENDER:
        run_in_blender()
    else:
        run_standalone()
