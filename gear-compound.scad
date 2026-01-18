// Part: Compound Gear (Two-Stage)
// Quantity: 1
// Color: White
// Source: User specification

use <../libraries/bun-gear.scad>

epsilon = 0.001;
$fn = 32;

// Layer A - Large base gear
layer_a_outer_diameter = 10.0;  // Outer diameter including teeth
layer_a_tooth_height = 0.5;
layer_a_thickness = 1.0;
layer_a_teeth = 36;  // Number of teeth for 10mm outer diameter
layer_a_top_recess_depth = 0.2;
layer_a_top_recess_diameter = 8.4;

// Layer B - Small top gear
layer_b_outer_diameter = 4.75;  // Outer diameter including teeth
layer_b_tooth_height = 0.5;
layer_b_thickness = 1.18;
layer_b_teeth = 17;  // Number of teeth for 4.75mm outer diameter

// Central hole feature
hole_diameter = 1.6;
hole_depth = layer_a_thickness + layer_b_thickness;  // Through-hole: 2.18mm total

// Layer A module - Large base gear
module layer_a(teeth, outer_diameter, tooth_height, thickness, top_recess_depth, top_recess_diameter) {
    difference() {
        simple_gear(
            teeth = teeth,
            outer_diameter = outer_diameter,
            tooth_height = tooth_height,
            thickness = thickness
        );

        // Cylindrical recess on top surface
        translate([0, 0, thickness - top_recess_depth + epsilon])
            cylinder(h = top_recess_depth + epsilon, d = top_recess_diameter);
    }
}

// Layer B module - Small top gear
module layer_b(teeth, outer_diameter, tooth_height, thickness) {
    simple_gear(
        teeth = teeth,
        outer_diameter = outer_diameter,
        tooth_height = tooth_height,
        thickness = thickness
    );
}

// Assembly
color("white")
difference() {
    union() {
        // Layer A at origin
        layer_a(layer_a_teeth, layer_a_outer_diameter, layer_a_tooth_height, layer_a_thickness, layer_a_top_recess_depth, layer_a_top_recess_diameter);

        // Layer B shifted down by 0.2mm from the top of Layer A
        translate([0, 0, layer_a_thickness - 0.2])
            layer_b(layer_b_teeth, layer_b_outer_diameter, layer_b_tooth_height, layer_b_thickness);
    }

    // Central through-hole
    translate([0, 0, -epsilon])
        cylinder(h = hole_depth + 2*epsilon, d = hole_diameter);
}
