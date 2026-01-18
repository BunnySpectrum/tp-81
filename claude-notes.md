# Claude Notes

## Lessons Learned: Creating Screws (case-screw.scad, pcb-screw.scad)

### Iterative Development Works Well
- Started with basic cylinder shapes for head and shaft
- Added threaded shaft rendering as a second step
- Added Phillips pattern as a third step
- This incremental approach allowed the user to verify each change before moving on

### Key Screw Parameters
- **Head**: diameter, height, Phillips dimensions (width, length, depth)
- **Shaft**: core diameter, thread outer diameter, height, thread pitch
- Shaft height is calculated as: overall length minus head height

### Thread Implementation
- Used `linear_extrude` with `twist` parameter to create helical threads
- Thread profile is a triangular polygon positioned at the shaft radius
- Number of turns = shaft height / thread pitch
- Negative twist creates right-hand threads (standard)

### Phillips Pattern Implementation
- Created by subtracting two perpendicular rectangular slots from the head
- Use `epsilon` (small offset like 0.001) to avoid z-fighting issues at surfaces
- Scale Phillips dimensions proportionally to head size

### Color Conventions
- Silver (`color("silver")`) for standard screws
- Dark grey (`color([0.15, 0.15, 0.15])`) for black oxide or dark screws

### Things to Ask User When Not Provided
- Shaft diameter
- Thread pitch
- Thread outer diameter (or thread depth)
- These can use placeholder values initially, then be refined

## Lessons Learned: Gear Parts with Layered Features

### Common Gear Structure
- **Layer A (base)**: Gear with teeth - specify outer diameter with teeth and thickness
- **Layer B (top)**: Often a cylinder sitting on top of the gear - specify diameter and height
- Layers are stacked in Z, with Layer B positioned at `layer_a_thickness`

### Center Holes with Bumps/Notches
- Center holes go through all layers
- A "bump" along the center hole creates a ridge/key inside the hole
- Specify bump width and thickness (how far it protrudes into the hole)
- Useful for alignment or keying with shafts

### Annular Ring Cutouts
- Used to create ring-shaped grooves on top or bottom of gears
- Parameters: depth, inner diameter, outer diameter
- **Bottom ring**: positioned at Z=0, cuts upward into material
- **Top ring**: positioned at `thickness - depth`, cuts downward into material
- Naming convention: `layer_a_ring_bottom_*` or `layer_a_ring_top_*`

### Cylinder Recesses vs Annular Rings
- **Annular ring**: removes material between inner and outer diameter (donut shape)
- **Cylinder recess**: removes material as a simple cylinder (no inner diameter)
- When converting ring to recess, rename from `ring_*` to `recess_*` for clarity

### Nesting Layers in Recesses
- To nest Layer B into a recess on Layer A, shift Layer B down by the recess depth
- Example: `translate([0, 0, layer_a_thickness - recess_depth])`
- This creates interlocking/mating features between layers

## Tips for Working with the OpenSCAD Agent

### Be Specific About Modifications
- Specify exactly which layer to modify (Layer A, Layer B, etc.)
- Indicate whether cutouts are on top (+Z) or bottom (-Z)
- Provide all dimensions: depth, diameters, widths

### Variable Naming Conventions
- Use descriptive prefixes: `layer_a_`, `layer_b_`, etc.
- Use suffixes that describe the feature: `_depth`, `_diameter`, `_thickness`
- Be consistent: `ring_bottom_*` vs `ring_top_*` for position
- Rename variables when feature type changes (e.g., `ring` → `recess`)

### Construction Order Matters
- Build layers first, then apply cutouts
- Apply layer-specific cutouts before cross-layer features (like center holes)
- This makes the boolean operations cleaner and more predictable

### Iterative Refinement
- Start with basic geometry, then add features incrementally
- Rename variables as the design evolves to keep code clear
- The agent handles both adding new features and renaming existing ones well
