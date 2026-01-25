// Part: Axle 1
// Quantity: 1
// Color: Silver
// Source: User specification


epsilon = 0.001;

$fn = 32;

// Layer A parameters
layer_a_diameter = 1.4;
layer_a_height = 0.65;

// Layer B parameters
layer_b_diameter = 1.3;
layer_b_height = 0.2;

// Layer C parameters
layer_c_diameter = 1.4;
layer_c_height = 46.65;

// Layer D parameters
layer_d_diameter = 1.0;
layer_d_height = 2.3;

// Layer E parameters
layer_e_diameter = 0.8;
layer_e_height = 0.4;

// Layer F parameters
layer_f_diameter = 1.0;
layer_f_height = 0.2;

// Layer G parameters
layer_g_diameter = 0.6;
layer_g_height = 0.2;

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

module layer_f(diameter, height) {
    cylinder(h = height, d = diameter);
}

module layer_g(diameter_start, diameter_end, height) {
    cylinder(h = height, d1 = diameter_start, d2 = diameter_end);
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

    translate([0, 0, layer_a_height + layer_b_height + layer_c_height + layer_d_height + layer_e_height])
        layer_f(layer_f_diameter, layer_f_height);

    translate([0, 0, layer_a_height + layer_b_height + layer_c_height + layer_d_height + layer_e_height + layer_f_height])
        layer_g(layer_f_diameter, layer_g_diameter, layer_g_height);
}
