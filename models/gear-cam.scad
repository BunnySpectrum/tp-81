// Part: Gear Cam
// Quantity: 1
// Color: Dark brown
// Source: User specification

include <../libs/bun-gear.scad>;

epsilon = 0.01;
$fn = 128;

// Layer A: Large gear with annular ring cutout
layer_a_outer_diameter = 9.15;
layer_a_thickness = 1.95;
layer_a_teeth = round(layer_a_outer_diameter * 3.5);  // Calculated: ~32 teeth
layer_a_tooth_height = 0.5;
layer_a_ring_depth = 1;
layer_a_ring_outer_diameter = 5.85;
layer_a_ring_inner_diameter = 3;

// Layer B: Small cylinder (hub/shaft)
layer_b_diameter = 2.2;
layer_b_height = 1.6;

// Layer C: Medium cylinder
layer_c_diameter = 5.6;
layer_c_height = 1;

// Layer D: Small gear
layer_d_outer_diameter = 5.6;
layer_d_thickness = 1;
layer_d_teeth = round(layer_d_outer_diameter * 3.5);  // Calculated: ~20 teeth
layer_d_tooth_height = 0.5;

// Center hole through all layers
center_hole_diameter = 1.6;

// Total height calculation
total_height = layer_a_thickness + layer_b_height + layer_c_height + layer_d_thickness;

module layer_a(outer_diameter, thickness, teeth, tooth_height, ring_depth, ring_outer_diameter, ring_inner_diameter) {
    difference() {
        simple_gear(teeth=teeth, outer_diameter=outer_diameter, tooth_height=tooth_height, thickness=thickness);
        // Annular ring cutout on bottom
        translate([0, 0, -epsilon])
            difference() {
                cylinder(h=ring_depth + epsilon, d=ring_outer_diameter);
                translate([0, 0, -epsilon])
                    cylinder(h=ring_depth + 3*epsilon, d=ring_inner_diameter);
            }
    }
}

module layer_b(diameter, height, cam_end_diameter, cam_start_angle=-120, cam_stop_angle=6) {
    cam_steps = 20;
    start_radius = diameter / 2;
    end_radius = cam_end_diameter / 2;
    cam_sweep_angle = cam_stop_angle - cam_start_angle;

    union() {
        // Base cylinder
        cylinder(h=height, d=diameter);

        // Cam surface - gradual transition from diameter to cam_end_diameter
        for (i = [0:cam_steps-1]) {
            angle1 = cam_start_angle + i * cam_sweep_angle / cam_steps;
            angle2 = cam_start_angle + (i + 1) * cam_sweep_angle / cam_steps;
            r1 = start_radius + (end_radius - start_radius) * (i / cam_steps);
            r2 = start_radius + (end_radius - start_radius) * ((i + 1) / cam_steps);

            hull() {
                rotate([0, 0, angle1])
                    translate([r1, 0, 0])
                        cylinder(h=height, d=0.01, $fn=8);
                rotate([0, 0, angle2])
                    translate([r2, 0, 0])
                        cylinder(h=height, d=0.01, $fn=8);
                // Connect back to center cylinder
                rotate([0, 0, angle1])
                    translate([start_radius, 0, 0])
                        cylinder(h=height, d=0.01, $fn=8);
                rotate([0, 0, angle2])
                    translate([start_radius, 0, 0])
                        cylinder(h=height, d=0.01, $fn=8);
            }
        }
    }
}

module layer_c(diameter, height, teeth, active_teeth=[0, 1]) {
    tooth_angle = 360 / teeth;
    // Calculate sector to cut: spans from first tooth to last tooth in active_teeth
    start_angle = min(active_teeth) * tooth_angle;
    end_angle = (max(active_teeth)) * tooth_angle;
    sector_angle = end_angle - start_angle;

    difference() {
        cylinder(h=height, d=diameter);
        // Cut out sector under the active teeth
        translate([0, 0, -epsilon])
            rotate([0, 0, start_angle])
                linear_extrude(height=height + 2*epsilon)
                    polygon([
                        [0, 0],
                        [diameter * cos(0), diameter * sin(0)],
                        [diameter * cos(sector_angle/2), diameter * sin(sector_angle/2)],
                        [diameter * cos(sector_angle), diameter * sin(sector_angle)]
                    ]);
    }
}

module layer_d(outer_diameter, thickness, teeth, tooth_height) {
    // Only two adjacent teeth
    simple_gear(teeth=teeth, outer_diameter=outer_diameter, tooth_height=tooth_height, thickness=thickness, active_teeth=[0, 1]);
}

// Assembly
color([0.36, 0.2, 0.09])  // Dark brown
difference() {
    union() {
        // Layer A at origin
        layer_a(layer_a_outer_diameter, layer_a_thickness, layer_a_teeth, layer_a_tooth_height,
                layer_a_ring_depth, layer_a_ring_outer_diameter, layer_a_ring_inner_diameter);

        // Layer B stacked on top of Layer A
        translate([0, 0, layer_a_thickness])
            layer_b(layer_b_diameter, layer_b_height, layer_c_diameter);

        // Layer C stacked on top of Layer B
        translate([0, 0, layer_a_thickness + layer_b_height])
            layer_c(layer_c_diameter, layer_c_height, layer_d_teeth);

        // Layer D stacked on top of Layer C
        translate([0, 0, layer_a_thickness + layer_b_height + layer_c_height])
            layer_d(layer_d_outer_diameter, layer_d_thickness, layer_d_teeth, layer_d_tooth_height);
    }

    // Center hole through all layers
    translate([0, 0, -epsilon])
        cylinder(h=total_height + 2*epsilon, d=center_hole_diameter);
}
