// Part: Double Stacked Gear (Translucent)
// Quantity: 1
// Color: Translucent clear
// Source: User specification

include <../libs/bun-gear.scad>;

$fn = 128;
epsilon = 0.01;

// Layer A parameters (larger base gear)
layer_a_outer_diameter = 6.6;
layer_a_thickness = 1.0;
layer_a_teeth = 23;  // Calculated as 6.6 * 3.5 ≈ 23
layer_a_tooth_height = 0.5;
layer_a_bottom_recess_diameter = 3;
layer_a_bottom_recess_depth = 0.4;
layer_a_top_recess_diameter = 4.9;
layer_a_top_recess_depth = 0.2;

// Layer B parameters (smaller top gear)
layer_b_outer_diameter = 3.0;
layer_b_thickness = 1.6;
layer_b_teeth = 11;  // Calculated as 3.0 * 3.5 ≈ 10.5, rounded to 11
layer_b_tooth_height = 0.5;

// Center hole through all layers
center_hole_diameter = 0.75;

module layer_a(outer_diameter, thickness, teeth, tooth_height, bottom_recess_diameter, bottom_recess_depth, top_recess_diameter, top_recess_depth) {
    difference() {
        simple_gear(
            teeth = teeth,
            outer_diameter = outer_diameter,
            tooth_height = tooth_height,
            thickness = thickness
        );

        // Bottom recess (-Z side)
        translate([0, 0, -epsilon])
            cylinder(h = bottom_recess_depth + epsilon, d = bottom_recess_diameter);

        // Top recess (+Z side)
        translate([0, 0, thickness - top_recess_depth])
            cylinder(h = top_recess_depth + epsilon, d = top_recess_diameter);
    }
}

module layer_b(outer_diameter, thickness, teeth, tooth_height) {
    simple_gear(
        teeth = teeth,
        outer_diameter = outer_diameter,
        tooth_height = tooth_height,
        thickness = thickness
    );
}

// Assembly
alpha = 1;
color([1, 1, 1, alpha]) {
    difference() {
        union() {
            // Layer A - base gear at origin
            layer_a(layer_a_outer_diameter, layer_a_thickness, layer_a_teeth, layer_a_tooth_height, layer_a_bottom_recess_diameter, layer_a_bottom_recess_depth, layer_a_top_recess_diameter, layer_a_top_recess_depth);

            // Layer B - smaller gear stacked on top
            translate([0, 0, layer_a_thickness - layer_a_top_recess_depth])
                layer_b(layer_b_outer_diameter, layer_b_thickness, layer_b_teeth, layer_b_tooth_height);
        }

        // Center hole through all layers
        translate([0, 0, -epsilon])
            cylinder(h = layer_a_thickness + layer_b_thickness + 2*epsilon, d = center_hole_diameter);
    }
}
