# Render Color Support: 3D Model Formats for Blender

## The Problem

Blender 5.x does not have native 3MF support with color/material preservation. This document outlines community solutions for handling colored 3D models.

## Community Consensus

### 1. OBJ Format - Most Practical for Colors

This is the **most commonly recommended** approach when you need colors in Blender:

- OBJ + MTL file pairs preserve color/material information
- Native Blender support (no addon needed)
- Works reliably across versions
- **Downside**: Two-file system - you need to keep .obj and .mtl together (zip them if sharing)

### 2. 3MF with Addon - For Serious 3D Printing Workflows

Several community addons exist:

- [Ghostkeeper/Blender3mfFormat](https://github.com/Ghostkeeper/Blender3mfFormat) - Most established, but has issues with Blender 4.4+
- [shusain/3mf-import-and-color-split](https://github.com/shusain/3mf-import-and-color-split) - More recent, designed for Bambu Studio workflows
- [Korchy/blender_3mf](https://github.com/Korchy/blender_3mf) - Alternative option

### 3. Separate STL per Color - Common Workaround

Many users export a separate STL for each color, then import and assign materials in Blender/slicer. This is a practical approach mentioned in [Bambu forums](https://forum.bambulab.com/t/openscad-bambu-studio-and-3mf-files/96641).

## OpenSCAD-Specific Tools

If exporting from OpenSCAD with colors:

- [pycolorscad](https://github.com/thatdecade/pycolorscad) - Python script that exports color-preserving 3MF from OpenSCAD
- [colorscad](https://github.com/jschobben/colorscad) - Bash script for similar workflow

## Format Comparison

| Format | Color Support | Blender Native | Notes |
|--------|---------------|----------------|-------|
| STL | No | Yes | Simple, widely compatible, no colors |
| OBJ | Yes (via .mtl) | Yes | Best balance of compatibility and features |
| 3MF | Yes | No (addon needed) | Best for 3D printing workflows |

## Recommendation

For Blender 5.x, **OBJ is the safest choice** since it has native support. If 3MF is important to your workflow (especially for multi-material printing), try the [shusain addon](https://github.com/shusain/3mf-import-and-color-split) first as it's more actively maintained.

## Sources

- [Obico - 3D Printing File Formats Comparison](https://www.obico.io/blog/understanding-key-3d-printing-file-formats-stl-obj-amf-3mf-side-by-side/)
- [Xometry - 3D Printing File Formats](https://xometry.pro/en/articles/3d-printing-file-formats/)
- [OpenSCAD GitHub - Color support on export in 3MF](https://github.com/openscad/openscad/issues/5848)
- [Hackaday - OpenSCAD In Living Color](https://hackaday.com/2025/10/14/openscad-in-living-color/)
