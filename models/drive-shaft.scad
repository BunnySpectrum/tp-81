// Part: Drive Shaft
// Quantity: 1
// Color: brass yellow
// Source: User specification

include <../libraries/BOSL2/std.scad>
include <../libraries/BOSL2/threading.scad>

epsilon = 0.001;

$fn = 32;

// Layer A parameters
layer_a_diameter = 1.95;
layer_a_height = 4.1;

// Layer B parameters
layer_b_diameter = 3.0;
layer_b_height = 6.0;

// Layer C parameters
layer_c_diameter = 4.45;
layer_c_height = 30.0;
layer_c_helix_twist_rate = 70;  // degrees per unit height
layer_c_helix_cut_width = 1;   // width of the helical groove
layer_c_helix_cut_depth = 1;   // depth of cut into cylinder
layer_c_helix_start = 1.8;     // helix starts this far from bottom
layer_c_helix_end = 2.45;      // helix ends this far from top

// Layer D parameters
layer_d_diameter = 3.45;
layer_d_height = 4.1;
layer_d_pocket_x = 0.2;      // pocket length in X
layer_d_pocket_y = 1.2;      // pocket length in Y
layer_d_pocket_depth = 2;    // pocket cut depth in Z

// Layer E parameters
layer_e_diameter = 1.75;
layer_e_height = 0.5;

// Layer F parameters
layer_f_diameter = 1.95;
layer_f_height = 2.8;

// Layer G parameters
layer_g_diameter = 1.55;
layer_g_height = 4.1;

// Layer H parameters
layer_h_diameter = 1.4;
layer_h_height = 1.8;

// Layer I parameters
layer_i_diameter = 0.7;
layer_i_height = 0.2;

// Layer J parameters
layer_j_diameter = 1.4;
layer_j_height = 0.7;

// Pocket parameters for layers H, I, J
layers_hij_pocket_depth = 0.4;
layers_hij_pocket_width = max(layer_h_diameter, layer_i_diameter, layer_j_diameter);
layers_hij_pocket_length = layer_h_height + layer_i_height + layer_j_height;
layers_hij_pocket_start_x = max(layer_h_diameter/2, layer_i_diameter/2, layer_j_diameter/2);

// Layer modules
module layer_a(diameter, height) {
    cylinder(h = height, d = diameter);
}

module layer_b(diameter, height) {
    cylinder(h = height, d = diameter);
}

module layer_c(diameter, height, twist_rate, cut_width, cut_depth, helix_start, helix_end) {
    radius = diameter / 2;
    helix_height = height - helix_start - helix_end;
    total_twist = twist_rate * helix_height;  // total rotation in degrees
    turns = total_twist / 360;  // number of complete turns

    difference() {
        translate([0, 0, epsilon])
        cylinder(h = height-2*epsilon, d = diameter);

        // First helical cut using BOSL2 helix() and path_sweep()
        translate([0, 0, helix_start]) {
            // Generate helix path - right-handed (positive turns)
            helix_path = helix(l=helix_height, turns=turns-2, r=radius);

            // Create rectangular cross-section for the groove
            // rect([radial_depth, width_along_helix])
            groove_profile = rect([cut_depth + epsilon, cut_width]);

            // Sweep with method="natural" for consistent orientation on helices
            path_sweep(groove_profile, helix_path, method="natural", closed=false);
        }

        // Second helical cut, opposite direction (left-handed = negative turns)
        translate([0, 0, helix_start]) {
            // Generate helix path - left-handed (negative turns)
            helix_path_left = helix(l=helix_height, turns=-turns-2, r=radius);

            // Create rectangular cross-section for the groove
            groove_profile = rect([cut_depth + epsilon, cut_width]);

            // Sweep with method="natural" for consistent orientation on helices
            path_sweep(groove_profile, helix_path_left, method="natural", closed=false);
        }
    }
}

module layer_d(diameter, height, pocket_x, pocket_y, pocket_depth) {
    radius = diameter / 2;

    difference() {
        cylinder(h = height, d = diameter);

        // Pocket cutting downward toward -Z, starting from outer radius
        translate([radius - pocket_x, -pocket_y/2, height - pocket_depth])
            cube([pocket_x + epsilon, pocket_y, pocket_depth + epsilon]);

        // Circular pocket at bottom of rectangular pocket, cutting toward -X
        translate([radius, 0, height - pocket_depth])
            rotate([0, -90, 0])
                cylinder(h = pocket_x + 2*epsilon, d = pocket_y, center = false);
    }
}

module layer_e(diameter, height) {
    cylinder(h = height, d = diameter);
}

module layer_f(diameter, height) {
    cylinder(h = height, d = diameter);
}

module layer_g(diameter, height) {
    cylinder(h = height, d = diameter);
}

module layer_h(diameter, height) {
    cylinder(h = height, d = diameter);
}

module layer_i(diameter, height) {
    cylinder(h = height, d = diameter);
}

module layer_j(diameter, height) {
    cylinder(h = height, d = diameter);
}

// Combined layers H, I, J with pocket cut
module layers_hij(h_diameter, h_height, i_diameter, i_height, j_diameter, j_height,
                  pocket_depth, pocket_width, pocket_length, pocket_start_x) {
    difference() {
        union() {
            layer_h(h_diameter, h_height);
            translate([0, 0, h_height])
                layer_i(i_diameter, i_height);
            translate([0, 0, h_height + i_height])
                layer_j(j_diameter, j_height);
        }

        // Pocket on YZ plane, cutting from -X direction toward +X
        translate([-pocket_start_x - epsilon, -pocket_width/2 - epsilon, -epsilon])
            cube([pocket_depth + epsilon, pocket_width + 2*epsilon, pocket_length + 2*epsilon]);
    }
}

// Assembly - stacking layers vertically from bottom to top
color([0.85, 0.75, 0.35]) {
    layer_a(layer_a_diameter, layer_a_height);

    translate([0, 0, layer_a_height])
        layer_b(layer_b_diameter, layer_b_height);

    translate([0, 0, layer_a_height + layer_b_height])
        layer_c(layer_c_diameter, layer_c_height, layer_c_helix_twist_rate, layer_c_helix_cut_width, layer_c_helix_cut_depth, layer_c_helix_start, layer_c_helix_end);

    translate([0, 0, layer_a_height + layer_b_height + layer_c_height])
        layer_d(layer_d_diameter, layer_d_height, layer_d_pocket_x, layer_d_pocket_y, layer_d_pocket_depth);

    translate([0, 0, layer_a_height + layer_b_height + layer_c_height + layer_d_height])
        layer_e(layer_e_diameter, layer_e_height);

    translate([0, 0, layer_a_height + layer_b_height + layer_c_height + layer_d_height + layer_e_height])
        layer_f(layer_f_diameter, layer_f_height);

    translate([0, 0, layer_a_height + layer_b_height + layer_c_height + layer_d_height + layer_e_height + layer_f_height])
        layer_g(layer_g_diameter, layer_g_height);

    translate([0, 0, layer_a_height + layer_b_height + layer_c_height + layer_d_height + layer_e_height + layer_f_height + layer_g_height])
        layers_hij(layer_h_diameter, layer_h_height,
                   layer_i_diameter, layer_i_height,
                   layer_j_diameter, layer_j_height,
                   layers_hij_pocket_depth, layers_hij_pocket_width,
                   layers_hij_pocket_length, layers_hij_pocket_start_x);
}
