// Part: Small Gear End
// Quantity: 1
// Color: White
// Source: User specification

include <../libs/bun-gear.scad>;

epsilon = 0.01;

// Global settings
$fn = 128;

// Layer A: Gear base
layer_a_outer_diameter = 3.5;
layer_a_thickness = 1.8;
layer_a_teeth = 10;
layer_a_tooth_height = 0.5;  // Standard small gear tooth height

// Layer B: Cylinder on top
layer_b_diameter = 2.35;
layer_b_thickness = 0.83;
layer_b_plus_width = 0.5;

// Center hole parameters
hole_diameter = 1.15;
hole_bump_thickness = 0.25;
total_height = layer_a_thickness + layer_b_thickness;

module layer_a(outer_diameter, thickness, teeth, tooth_height) {
    simple_gear(teeth=teeth, outer_diameter=outer_diameter, tooth_height=tooth_height, thickness=thickness);
}

module layer_b(diameter, thickness, plus_width) {
    difference() {
        cylinder(h = thickness, d = diameter);

        // Plus-sign cutout - two perpendicular slots in XY plane
        translate([0, 0, 0])
            cube([diameter + epsilon, plus_width, thickness*2 + 2*epsilon], center = true);
        translate([0, 0, 0])
            cube([plus_width, diameter + epsilon, thickness*2 + 2*epsilon], center = true);
    }
}

module center_hole_with_bump(diameter, bump_thickness, height) {
    difference() {
        // Main hole
        cylinder(h = height + 2*epsilon, d = diameter);

        // Subtract the bump (creates a ridge inside the hole)
        translate([diameter/2 - bump_thickness/2, -diameter/2, 0])
            cube([bump_thickness, diameter, height + 2*epsilon]);
    }
}

// Assembly
color("white")
difference() {
    union() {
        // Layer A: Gear base at origin
        layer_a(layer_a_outer_diameter, layer_a_thickness, layer_a_teeth, layer_a_tooth_height);

        // Layer B: Cylinder on top of gear
        translate([0, 0, layer_a_thickness])
            layer_b(layer_b_diameter, layer_b_thickness, layer_b_plus_width);
    }

    // Center hole with bump through all layers
    translate([0, 0, -epsilon])
        center_hole_with_bump(hole_diameter, hole_bump_thickness, total_height);
}
