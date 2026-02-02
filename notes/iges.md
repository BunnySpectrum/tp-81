# IGES (Initial Graphics Exchange Specification)

## Overview

IGES is a neutral file format for exchanging CAD data between different systems. It was first published in January 1980 by the National Bureau of Standards (now NIST) and became an ANSI standard. It's widely used in automotive, aerospace, and shipbuilding industries.

## Specification Documents

| Version | Source | Notes |
|---------|--------|-------|
| 1.0 (1980) | [NIST NBSIR 80-1978](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nbsir80-1978.pdf) | Original specification |
| 2.0 | [GovInfo](https://www.govinfo.gov/content/pkg/GOVPUB-C13-33f9e9f969ac6d3d7a258f73cd8acf19/pdf/GOVPUB-C13-33f9e9f969ac6d3d7a258f73cd8acf19.pdf) | |
| 4.0 | [GovInfo](https://www.govinfo.gov/content/pkg/GOVPUB-C13-7b81ba8b0f709555f162cb496aa63b3b/pdf/GOVPUB-C13-7b81ba8b0f709555f162cb496aa63b3b.pdf) | First version with technical illustrations generated from IGES files |
| 5.3 | [Paul Bourke's mirror](https://paulbourke.net/dataformats/iges/IGES.pdf) | Most recent ANSI-approved version |

### Additional Resources

- [Wikipedia - IGES](https://en.wikipedia.org/wiki/IGES)
- [Eclipse IGES file specification](https://wiki.eclipse.org/IGES_file_Specification)

## Free IGES Viewers

### Desktop Software

| Software | Platform | Notes |
|----------|----------|-------|
| [IGS Viewer 2.3](https://igsviewer.com/) | Windows | Lightweight, simple. View modes: solid, wireframe, 2D projections |
| [FreeCAD](https://www.freecadweb.org/) | Windows, macOS, Linux | Full CAD software, not just a viewer |
| [eDrawings](https://www.edrawingsviewer.com/) | Windows, macOS | Free viewer from SolidWorks |

### Online/Browser-Based (no install)

| Service | Notes |
|---------|-------|
| [3DPEA](https://www.3dpea.com/en/view-IGES-online) | Free online viewer, also converts formats |
| [Marathon OS CAD Viewer](https://marathon-os.com/tools/iges/file-viewer) | Browser-based, files auto-delete after 24h |
| [ABViewer Online](https://3d-viewers.com/iges-viewer.html) | View and convert to DWG, STL, OBJ |

## File Structure

IGES files use a fixed-width column format (80 characters per line, similar to old punch cards).

### Five Sections

| Section | Letter | Description |
|---------|--------|-------------|
| Start | S | Header/comment information |
| Global | G | File metadata (units, precision, dates, author, etc.) |
| Directory Entry | D | Entity index (2 lines per entity, fixed field positions) |
| Parameter Data | P | Entity-specific data (comma-separated values) |
| Terminate | T | Section counts |

### Line Format

- **Columns 1-72**: Data content
- **Column 73**: Section letter (S, G, D, P, or T)
- **Columns 74-80**: Sequence number within section

## Common Entity Types

### Geometry Entities

| Type | Name | Description |
|------|------|-------------|
| 110 | Line | Straight line between two points |
| 116 | Point | 3D point |
| 126 | Rational B-Spline Curve | NURBS curve |
| 128 | Rational B-Spline Surface | NURBS surface |
| 190 | Plane Surface | Infinite plane defined by point and normal |

### B-Rep Topology Entities

| Type | Name | Description |
|------|------|-------------|
| 186 | Manifold Solid B-Rep Object | Top-level solid entity |
| 502 | Vertex | Topological vertex (references a point) |
| 504 | Edge | Topological edge (references curve and vertices) |
| 508 | Loop | Boundary loop (collection of edges) |
| 510 | Face | Topological face (references surface and loops) |
| 514 | Shell | Collection of faces forming a closed shell |

### Presentation Entities

| Type | Name | Description |
|------|------|-------------|
| 314 | Color Definition | RGB color (values as percentages 0-100) |

## Example: Simple Line Entity

```
     110       1       0       0       0       0       0       000000001D      1
     110       0       0       1       0                               0D      2
110,0.0,0.0,0.0,10.0,0.0,0.0;                                          1P      1
```

- **D section**: Two lines defining the entity (type 110 = line, pointer to parameter data line 1)
- **P section**: Entity type, start point (0,0,0), end point (10,0,0)

## Applying Color

Colors are applied by:
1. Creating a Color Definition entity (314) with RGB values
2. Setting the color field in the Directory Entry (column 13, first D line) to a negative pointer to the color entity

```
     314       1       0       0       0       0       0       000000001D      1
     314       0       0       1       0                          BLUE  D      2
     110       2       0       0       0       0       0      -1       1D      3
     110       0       0       1       0                               0D      4
314,20.0,40.0,100.0,4HBLUE;                                            1P      1
110,0.0,0.0,0.0,10.0,0.0,0.0;                                          3P      2
```

The `-1` in column 13 of the line entity points to directory entry 1 (the color definition).

## Notes

- IGES B-rep support varies across CAD applications
- STEP format (ISO 10303) is generally more reliable for solid geometry exchange
- Hand-writing IGES files is error-prone due to the strict column formatting and cross-reference requirements
