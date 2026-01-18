# 3D Animation Options for OpenSCAD Models

## Goal
Programmatically animate multiple OpenSCAD models using Python scripts that a Claude agent can generate and modify.

## Recommended Solution: Blender

**Blender** is the best choice for this workflow:

- Free and open-source
- Full Python API (`bpy` module)
- Runs on macOS
- Can import OBJ files exported from OpenSCAD (with MTL files for colors/materials)
- Supports headless/background execution for automation
- Large community and extensive documentation

## Alternative Options Considered

| Program | Python API | Animation | Notes |
|---------|------------|-----------|-------|
| **Blender** | Excellent (`bpy`) | Full support | Best overall choice |
| **FreeCAD** | Good | Limited | Better for CAD, weak animation |
| **Panda3D** | Native Python | Good | Game engine, more complex setup |
| **PyBullet** | Good | Physics-based | Focused on robotics simulation |
| **CadQuery** | Native Python | Minimal | CAD modeling only |

## Installation

### Blender
```bash
brew install --cask blender
```

### OpenSCAD (if not installed)
```bash
brew install openscad
```

## Workflow: OpenSCAD → OBJ → Blender Animation

### Step 1: Export OpenSCAD to OBJ

OpenSCAD exports OBJ files with accompanying MTL files that contain material/color information.

Command line:
```bash
openscad -o output.obj input.scad
# This creates both output.obj and output.mtl
```

Bash script (convert all .scad files):
```bash
./scad_to_obj.sh [input_folder] [output_folder]
```

Python automation:
```python
import subprocess

def scad_to_obj(scad_file: str, obj_file: str, variables: dict = None):
    """Convert OpenSCAD file to OBJ (with MTL for colors)."""
    cmd = ["openscad", "-o", obj_file]
    if variables:
        for key, value in variables.items():
            cmd.extend(["-D", f"{key}={value}"])
    cmd.append(scad_file)
    subprocess.run(cmd, check=True)
```

### Step 2: Import and Animate in Blender

Create a Python script (e.g., `animate.py`):
```python
import bpy
import math

# Clear default scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# Import OBJ (automatically loads .mtl for materials)
bpy.ops.wm.obj_import(filepath="part.obj")
obj = bpy.context.selected_objects[0]
obj.name = "MyPart"

# Set up animation - back and forth motion
fps = 24
duration_seconds = 2
total_frames = fps * duration_seconds

bpy.context.scene.frame_start = 1
bpy.context.scene.frame_end = total_frames

# Keyframe at start
obj.location = (0, 0, 0)
obj.keyframe_insert(data_path="location", frame=1)

# Keyframe at middle (moved)
obj.location = (10, 0, 0)
obj.keyframe_insert(data_path="location", frame=total_frames // 2)

# Keyframe at end (back to start)
obj.location = (0, 0, 0)
obj.keyframe_insert(data_path="location", frame=total_frames)

# Optional: Set interpolation to smooth
for fcurve in obj.animation_data.action.fcurves:
    for keyframe in fcurve.keyframe_points:
        keyframe.interpolation = 'BEZIER'

# Save the blend file
bpy.ops.wm.save_as_mainfile(filepath="animation.blend")
```

### Step 3: Run Blender Script

```bash
# With GUI (to preview)
blender --python animate.py

# Headless (for automation)
blender --background --python animate.py
```

### Step 4: Render Animation (Optional)

Add to your Python script:
```python
# Set render output
bpy.context.scene.render.filepath = "/path/to/output/frame_"
bpy.context.scene.render.image_settings.file_format = 'PNG'

# Render animation
bpy.ops.render.render(animation=True)
```

Or render to video:
```python
bpy.context.scene.render.filepath = "/path/to/output.mp4"
bpy.context.scene.render.image_settings.file_format = 'FFMPEG'
bpy.context.scene.render.ffmpeg.format = 'MPEG4'
bpy.ops.render.render(animation=True)
```

## Complete Pipeline Script

See `animate_pipeline.py` for a complete example that:
1. Converts multiple SCAD files to OBJ (with MTL for colors)
2. Imports them into Blender
3. Positions and animates them
4. Renders the result

## Helper Scripts

- `scad_to_obj.sh` - Bash script to convert all .scad files in a folder to OBJ
- `load_models.py` - Blender script to load all OBJ files from a folder into a scene

## Claude Agent Integration

A Claude agent can modify the animation behavior by editing the Python scripts. Key parameters to expose:

- **Motion paths**: Linear, circular, custom bezier curves
- **Timing**: Frame counts, easing functions
- **Positioning**: Initial locations, rotation, scale
- **Multi-part coordination**: Relative motion, constraints

Example prompt for agent:
> "Modify the animation so part A rotates 90 degrees while part B slides 5mm to the right over 2 seconds"

## Why OBJ Instead of 3MF?

Blender 5.x does not have native 3MF support. OBJ format was chosen because:

- Native Blender support (no addon needed)
- MTL files preserve color/material information from OpenSCAD
- Works reliably across Blender versions
- OpenSCAD has good OBJ export support

See `render-color-support.md` for more details on format options.
