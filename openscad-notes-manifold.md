# OpenSCAD 2-Manifold Notes

## What is a 2-Manifold?

In OpenSCAD, "Object may not be a valid 2-manifold" means the model has geometric issues that make it unsuitable for 3D printing or certain rendering operations.

A **2-manifold** is a surface where:
- Every edge is shared by exactly 2 faces
- The surface is "watertight" with no holes
- The inside and outside of the object are clearly defined

## Common Causes of Non-Manifold Geometry

1. **Zero-thickness walls** - Two faces occupying the same plane with no volume between them

2. **Intersecting faces** - Internal geometry that creates ambiguous surfaces

3. **Dangling edges/vertices** - Edges connected to only one face, or isolated vertices

4. **T-junctions** - Where an edge from one face meets the middle of another face's edge

5. **Duplicate/overlapping geometry** - Multiple copies of the same face occupying the same space

6. **Boolean operation failures** - When `union()`, `difference()`, or `intersection()` operations involve objects that touch at edges or vertices rather than overlapping properly

## How to Fix Non-Manifold Geometry

- Ensure objects overlap slightly (e.g., by 0.01mm) before boolean operations instead of having faces perfectly aligned
- Use `render()` to force CGAL evaluation and identify problem areas
- Check for degenerate geometry (zero-area faces, zero-length edges)
- In `difference()` operations, make the subtracted object slightly larger to ensure clean cuts

### Example Fix

```openscad
// Bad - faces exactly touch
difference() {
    cube([10, 10, 10]);
    translate([10, 0, 0]) cube([5, 5, 5]);
}

// Good - slight overlap
difference() {
    cube([10, 10, 10]);
    translate([9.99, 0, -0.01]) cube([5.02, 5, 5.02]);
}
```

## Detecting Manifold Issues

There's no truly fast way to detect manifold issues because the check happens during CGAL geometry evaluation. However, here are strategies to speed up detection:

### 1. Command-line Export (faster than image render)

```bash
openscad -o test.stl model.scad
```

This does geometry evaluation and reports manifold warnings without the raytracing overhead.

### 2. Test Components in Isolation

```openscad
// Comment out most of the model, test suspicious parts
render() suspicious_module();
```

### 3. Use the Manifold Backend (OpenSCAD 2023+)

In Preferences → Advanced, enable "Manifold" as the geometry backend. It's significantly faster than CGAL and will still report issues.

### 4. Export and Use External Tools

Export to STL, then use fast mesh analysis tools:

```bash
# admesh - very fast
admesh --info model.stl

# meshlab command line
meshlabserver -i model.stl -s check_manifold.mlx
```

### 5. Reduce $fn Temporarily

```openscad
$fn = 16;  // Low for testing, increase for final render
```

Lower polygon counts evaluate much faster while still catching most manifold issues.

### 6. Use render(convexity=n) Strategically

Force early evaluation of problem areas without rendering the whole model.

## Best Practice

Build incrementally and test often, rather than trying to validate a complete complex model all at once.
