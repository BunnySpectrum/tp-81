// Part: Gear with Notch
// Quantity: 1
// Color: White
// Source: User specification

include <../libs/bun-gear.scad>;

epsilon = 0.01;
$fn = 32;

// Layer A - Gear
layer_a_outer_diameter = 9.1;
layer_a_tooth_height = 0.5;  // Standard tooth height for small gears
layer_a_teeth = 32;  // Calculated as outer_diameter * 3.5
layer_a_thickness = 1.2;
layer_a_ring_bottom_depth = 0.4;  // Depth of annular ring cutout on bottom
layer_a_ring_bottom_inner_diameter = 4.55;
layer_a_ring_bottom_outer_diameter = 7.0;
layer_a_ring_top_depth = 0.2;  // Depth of annular ring cutout on top
layer_a_ring_top_inner_diameter = 4.2;
layer_a_ring_top_outer_diameter = 7.0;

// Layer B - Cylinder
layer_b_diameter = 4.2;
layer_b_height = 0.85;

// Center hole
center_hole_diameter = 3.5;
center_hole_bump_width = 1.0;
center_hole_bump_thickness = 0.45;

// Derived measurements
total_height = layer_a_thickness + layer_b_height;  // 1.2 + 0.85 = 2.05

module layer_a(teeth, outer_diameter, tooth_height, thickness, ring_bottom_depth, ring_bottom_inner_diameter, ring_bottom_outer_diameter, ring_top_depth, ring_top_inner_diameter, ring_top_outer_diameter) {
    difference() {
        // Base gear
        simple_gear(
            teeth = teeth,
            outer_diameter = outer_diameter,
            tooth_height = tooth_height,
            thickness = thickness
        );

        // Annular ring cutout on bottom (-Z side)
        translate([0, 0, -epsilon])
            linear_extrude(height = ring_bottom_depth + epsilon)
                difference() {
                    circle(d = ring_bottom_outer_diameter);
                    circle(d = ring_bottom_inner_diameter);
                }

        // Annular ring cutout on top (+Z side)
        translate([0, 0, thickness - ring_top_depth])
            linear_extrude(height = ring_top_depth + epsilon)
                difference() {
                    circle(d = ring_top_outer_diameter);
                    circle(d = ring_top_inner_diameter);
                }
    }
}

module layer_b(diameter, height) {
    cylinder(h = height, d = diameter);
}

module center_hole_with_bump(hole_diameter, bump_width, bump_thickness, total_height) {
    difference() {
        // Main center hole
        translate([0, 0, -epsilon])
            cylinder(h = total_height + 2*epsilon, d = hole_diameter);

        // Subtract the bump (creates the notch inside the hole)
        translate([-bump_thickness, -hole_diameter/2, -epsilon])
            cube([bump_width, bump_thickness, total_height + 2*epsilon]);
    }
}

// Assembly
color("white")
difference() {
    union() {
        // Layer A - Gear base
        layer_a(layer_a_teeth, layer_a_outer_diameter, layer_a_tooth_height, layer_a_thickness, layer_a_ring_bottom_depth, layer_a_ring_bottom_inner_diameter, layer_a_ring_bottom_outer_diameter, layer_a_ring_top_depth, layer_a_ring_top_inner_diameter, layer_a_ring_top_outer_diameter);

        // Layer B - Cylinder stacked on top
        translate([0, 0, layer_a_thickness])
            layer_b(layer_b_diameter, layer_b_height);
    }

    // Center hole with bump
    center_hole_with_bump(center_hole_diameter, center_hole_bump_width, center_hole_bump_thickness, total_height);
}
