// Part: Triple-Layer Compound Gear
// Quantity: 1
// Color: White
// Source: User specification

use <../libraries/bun-gear.scad>

epsilon = 0.001;
$fn = 32;

// Layer A - Large base gear
layer_a_outer_diameter = 7.9;  // Outer diameter including teeth
layer_a_tooth_height = 0.5;
layer_a_thickness = 1.0;
layer_a_teeth = 28;  // Number of teeth for 7.9mm outer diameter
layer_a_ring_bottom_depth = 0.1;
layer_a_ring_bottom_outer_diameter = 4.9;
layer_a_ring_bottom_inner_diameter = 2.3;

// Layer B - Small middle gear
layer_b_outer_diameter = 4.8;  // Outer diameter including teeth
layer_b_tooth_height = 0.5;
layer_b_thickness = 1.3;
layer_b_teeth = 17;  // Number of teeth for 4.8mm outer diameter

// Layer C - Top cylinder
layer_c_diameter = 3.35;
layer_c_thickness = 1.7;

// Central hole feature
hole_diameter = 1.5;
hole_depth = layer_a_thickness + layer_b_thickness + layer_c_thickness;  // Through-hole: 4.0mm total

// Layer A module - Large base gear
module layer_a(teeth, outer_diameter, tooth_height, thickness, ring_bottom_depth, ring_bottom_outer_diameter, ring_bottom_inner_diameter) {
    difference() {
        simple_gear(
            teeth = teeth,
            outer_diameter = outer_diameter,
            tooth_height = tooth_height,
            thickness = thickness
        );

        // Annular cutout on bottom (-Z side) - ring-shaped groove
        translate([0, 0, -epsilon])
            difference() {
                cylinder(h = ring_bottom_depth + epsilon, d = ring_bottom_outer_diameter);
                translate([0, 0, -epsilon])
                    cylinder(h = ring_bottom_depth + 3*epsilon, d = ring_bottom_inner_diameter);
            }
    }
}

// Layer B module - Small middle gear
module layer_b(teeth, outer_diameter, tooth_height, thickness) {
    simple_gear(
        teeth = teeth,
        outer_diameter = outer_diameter,
        tooth_height = tooth_height,
        thickness = thickness
    );
}

// Layer C module - Top cylinder
module layer_c(diameter, thickness) {
    cylinder(h = thickness, d = diameter);
}

// Assembly
color("white")
difference() {
    union() {
        // Layer A at origin
        layer_a(layer_a_teeth, layer_a_outer_diameter, layer_a_tooth_height, layer_a_thickness, layer_a_ring_bottom_depth, layer_a_ring_bottom_outer_diameter, layer_a_ring_bottom_inner_diameter);

        // Layer B stacked on top of Layer A
        translate([0, 0, layer_a_thickness])
            layer_b(layer_b_teeth, layer_b_outer_diameter, layer_b_tooth_height, layer_b_thickness);

        // Layer C stacked on top of Layer B
        translate([0, 0, layer_a_thickness + layer_b_thickness])
            layer_c(layer_c_diameter, layer_c_thickness);
    }

    // Central through-hole
    translate([0, 0, -epsilon])
        cylinder(h = hole_depth + 2*epsilon, d = hole_diameter);
}
