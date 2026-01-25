// Part: Roller
// Quantity: 1
// Color: Silver
// Source: User specification

epsilon = 0.001;

$fn = 32;

// Layer A parameters
layer_a_diameter = 0.8;
layer_a_height = 0.8;

// Layer B parameters
layer_b_diameter = 1.6;
layer_b_height = 4.85;

// Layer C parameters
layer_c_diameter = 0.95;
layer_c_height = 7.15;

// Layer D parameters (same as B)
layer_d_diameter = 1.6;
layer_d_height = 4.85;

// Layer E parameters (same as A)
layer_e_diameter = 0.8;
layer_e_height = 0.8;

// Layer modules
module layer_a(diameter, height) {
    cylinder(h = height, d = diameter);
}

module layer_b(diameter, height) {
    cylinder(h = height, d = diameter);
}

module layer_c(diameter, height) {
    cylinder(h = height, d = diameter);
}

module layer_d(diameter, height) {
    cylinder(h = height, d = diameter);
}

module layer_e(diameter, height) {
    cylinder(h = height, d = diameter);
}

// Assembly - stacking layers vertically from bottom to top
color([0.75, 0.75, 0.75]) {
    layer_a(layer_a_diameter, layer_a_height);

    translate([0, 0, layer_a_height])
        layer_b(layer_b_diameter, layer_b_height);

    translate([0, 0, layer_a_height + layer_b_height])
        layer_c(layer_c_diameter, layer_c_height);

    translate([0, 0, layer_a_height + layer_b_height + layer_c_height])
        layer_d(layer_d_diameter, layer_d_height);

    translate([0, 0, layer_a_height + layer_b_height + layer_c_height + layer_d_height])
        layer_e(layer_e_diameter, layer_e_height);
}
