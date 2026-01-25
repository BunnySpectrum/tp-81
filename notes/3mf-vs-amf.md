# 3MF vs AMF Format Comparison

## Overview

Both formats are modern replacements for STL that support colors, materials, and metadata. This document summarizes findings from testing OpenSCAD exports.

## Format Comparison

| Aspect | AMF | 3MF |
|--------|-----|-----|
| **Format** | XML (uncompressed) | ZIP containing XML |
| **File Size** | Larger (~2x) | Smaller (compressed) |
| **Color Support** | Native `<color>` tags | Native materials/colors |
| **Industry Adoption** | Declining | Dominant (Microsoft-backed) |
| **Specification** | ASTM standard | 3MF Consortium |

## OpenSCAD Color Export

**Key Finding:** OpenSCAD 2021.01 does NOT export colors to either format.

- The `color()` function in OpenSCAD is used for preview rendering only
- Exported 3MF and AMF files contain geometry but no color/material data
- OpenSCAD 2024+ added proper color export to 3MF

### Test Results (OpenSCAD 2021.01)

```
models/bracket.scad → renders/bracket.3mf (68KB) - no color data
models/bracket.scad → renders/bracket.amf (135KB) - no color data
```

Both files import into Blender/trimesh as colorless geometry.

## Recommendation

**Use 3MF** as the intermediate format because:

1. Smaller file sizes (50% smaller than AMF)
2. Better industry support and tooling
3. When OpenSCAD is updated to 2024+, colors will export automatically
4. No workflow changes needed - just update OpenSCAD

## Workflow Scripts

| Script | Purpose |
|--------|---------|
| `scripts/scad_to_obj.py` | SCAD → 3MF → OBJ (batch or single) |
| `scripts/scad_to_amf.py` | SCAD → AMF (single file, for testing) |
| `scripts/convert_3mf_to_obj.py` | 3MF → OBJ (standalone) |

## To Enable Color Export

Update OpenSCAD to version 2024 or later:

```bash
brew upgrade openscad
```

After updating, the existing `scad_to_obj.py` script will automatically produce OBJ files with MTL materials containing the colors defined in SCAD files.
