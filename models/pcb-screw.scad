// PCB Screw

include <../libraries/BOSL2/std.scad>
include <../libraries/BOSL2/screws.scad>

epsilon = 0.001;

// Layer A - Screw Head
layer_a_diameter = 3.15;
layer_a_height = 0.6;
layer_a_phillips_width = 0.4;
layer_a_phillips_length = 2.0;
layer_a_phillips_depth = 0.35;

// Layer B - Screw Shaft
layer_b_diameter = 1.35;
layer_b_height = 3.4;  // Overall length (4) minus head height (0.6)
layer_b_thread_pitch = 0.65;  // 0.9 - 0.25
layer_b_thread_outer_diameter = 1.7;  // Shaft diameter + thread height

module layer_a(diameter, height, phillips_width, phillips_length, phillips_depth) {
    difference() {
        cylinder(h = height, d = diameter, center = false, $fn = 32);

        // Phillips cross pattern
        translate([0, 0, height - phillips_depth + epsilon]) {
            // First slot
            translate([0, 0, phillips_depth / 2])
                cube([phillips_length, phillips_width, phillips_depth], center = true);
            // Second slot (perpendicular)
            translate([0, 0, phillips_depth / 2])
                cube([phillips_width, phillips_length, phillips_depth], center = true);
        }
    }
}

module layer_b(diameter, height, thread_pitch, thread_outer_diameter) {
    // anchor=TOP places the top of the rod at the origin, extending downward
    threaded_rod(d = thread_outer_diameter, l = height, pitch = thread_pitch, anchor=TOP, $fn = 32);
}

// Assembly
color([0.15, 0.15, 0.15]) {
    layer_a(layer_a_diameter, layer_a_height, layer_a_phillips_width, layer_a_phillips_length, layer_a_phillips_depth);
    layer_b(layer_b_diameter, layer_b_height, layer_b_thread_pitch, layer_b_thread_outer_diameter);
}
