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
