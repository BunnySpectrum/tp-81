    // Part: Circle Support
// Quantity: 1
// Color: Grey
// Source: User specification

epsilon = 0.001;
$fn = 32;

// Layer A: Box base
layer_a_width = 5.85;
layer_a_length = 5.85;
layer_a_thickness = 1.7;

// Layer A: Center hole
layer_a_hole_diameter = 3.5;

// Slits
slit_width = 0.4;
slit_depth = 0.9;
front_slit_from_right = 0.8;
back_slit_from_right = 1.4;

// Pocket on back face
pocket_width = 2.7;   // in X
pocket_height = 1;    // in Z
pocket_depth = 0.9;   // in Y

// Top pocket
top_pocket_width = 1.7;    // in X
top_pocket_length = 0.9;     // in Y
top_pocket_depth = 0.6;    // in Z (cutting down)
top_pocket_x = 0.6;        // offset in +X

// Left face pocket (YZ plane at -X)
left_pocket_height = 1;    // in Z
left_pocket_depth = 0.4;   // in X
left_pocket_length = 4.3;  // in Y (cut from front toward back)

// Left face secondary pocket (full height)
left_pocket2_width = 0.8;  // in Y
left_pocket2_y = 1;        // offset in +Y

// Left face third pocket
left_pocket3_length = 2;                                      // in Y
left_pocket3_height = (layer_a_thickness - left_pocket_height) / 2;  // in Z
left_pocket3_from_front = 1.9;                                // distance from +Y face

module layer_a(width, length, thickness, hole_diameter, slit_w, slit_d, front_slit_offset, back_slit_offset, pkt_w, pkt_h, pkt_d, top_pkt_w, top_pkt_l, top_pkt_d, top_pkt_x, left_pkt_h, left_pkt_d, left_pkt_len, left_pkt2_w, left_pkt2_y, left_pkt3_len, left_pkt3_h, left_pkt3_from_front) {

    difference() {
        // Main box
        cube([width, length, thickness], center = true);

        // Center hole
        translate([0, 0, 0])
            cylinder(h = thickness + 2*epsilon, d = hole_diameter, center = true);

        // Slits on front face (through all Z)
        front_slit_x = -width/2 + front_slit_offset;
        // front right slit
        translate([front_slit_x, length/2 - slit_d/2 + epsilon, 0])
            cube([slit_w, slit_d, thickness + 2*epsilon], center = true);
        // front left slit
        translate([-front_slit_x, length/2 - slit_d/2 + epsilon, 0])
            cube([slit_w, slit_d, thickness + 2*epsilon], center = true);

        // Slits on back face (through all Z)
        back_slit_x = -width/2 + back_slit_offset;
        // back right slit
        translate([back_slit_x, -length/2 + slit_d/2 - epsilon, 0])
            cube([slit_w, slit_d, thickness + 2*epsilon], center = true);
        // back left slit
        translate([-back_slit_x, -length/2 + slit_d/2 - epsilon, 0])
            cube([slit_w, slit_d, thickness + 2*epsilon], center = true);

        // Pocket on back face (centered at X=0, Z=0)
        translate([0, -length/2 + pkt_d/2 - epsilon, 0])
            cube([pkt_w, pkt_d, pkt_h], center = true);

        // Top pocket (on back, offset in +X)
        translate([top_pkt_x, -length/2 + top_pkt_l/2, thickness/2 - top_pkt_d/2 + epsilon])
            cube([top_pkt_w, top_pkt_l + epsilon, top_pkt_d], center = true);

        translate([-top_pkt_x, -length/2 + top_pkt_l/2, -thickness/2 + top_pkt_d/2 - epsilon])
            cube([top_pkt_w, top_pkt_l + epsilon, top_pkt_d], center = true);

        // Left face pocket (YZ plane at -X, starting from front face, cutting toward back)
        translate([-width/2 + left_pkt_d/2 - epsilon, length/2 - left_pkt_len/2, 0])
            cube([left_pkt_d, left_pkt_len + epsilon, left_pkt_h], center = true);

        // Right face pocket (YZ plane at +X, starting from front face, cutting toward back)
        translate([width/2 - left_pkt_d/2 + epsilon, length/2 - left_pkt_len/2, 0])
            cube([left_pkt_d, left_pkt_len + epsilon, left_pkt_h], center = true);

        // Left face secondary pocket (full height in Z, offset in +Y)
        translate([-width/2 + left_pkt_d/2 - epsilon, -left_pkt2_y, 0])
            cube([left_pkt_d, left_pkt2_w, thickness + 2*epsilon], center = true);

        // Right face secondary pocket (full height in Z, offset in -Y)
        translate([width/2 - left_pkt_d/2 + epsilon, -left_pkt2_y, 0])
            cube([left_pkt_d, left_pkt2_w, thickness + 2*epsilon], center = true);

        // Left face third pocket (starting from front, cutting toward back, top side)
        translate([-width/2 + left_pkt_d/2 - epsilon, length/2 - left_pkt3_from_front - left_pkt3_len/2, thickness/2 - left_pkt3_h/2])
            cube([left_pkt_d, left_pkt3_len, left_pkt3_h + epsilon], center = true);

        // Right face third pocket (starting from front, cutting toward back, bottom side)
        translate([width/2 - left_pkt_d/2 + epsilon, length/2 - left_pkt3_from_front - left_pkt3_len/2, -thickness/2 + left_pkt3_h/2])
            cube([left_pkt_d, left_pkt3_len, left_pkt3_h + epsilon], center = true);
    }
}

// Assembly
layer_a(layer_a_width, layer_a_length, layer_a_thickness, layer_a_hole_diameter, slit_width, slit_depth, front_slit_from_right, back_slit_from_right, pocket_width, pocket_height, pocket_depth, top_pocket_width, top_pocket_length, top_pocket_depth, top_pocket_x, left_pocket_height, left_pocket_depth, left_pocket_length, left_pocket2_width, left_pocket2_y, left_pocket3_length, left_pocket3_height, left_pocket3_from_front);
