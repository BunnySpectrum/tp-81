// Part: Bracket
// Quantity: 1
// Color: brass yellow
// Source: User specification

// Notes:
// This part is oriented with the origin in the lower-left. This means:
// 'right side' = most +X direction
// 'left side' = most -X direction
// 'near side' = most -Y direction
// 'far side' = most +Y direction
// 'top side' = most +Z direction
// 'bottom side' = most -Z direction

epsilon = 0.01;
$fn = 32;

wall_thickness = 0.8;

// Layer A: Rectangular base plate
layer_a_x = 48.5;  // X dimension
layer_a_y = 33.35;      // Y dimension
layer_a_height = 0.8;    // Z dimension (thickness)
layer_a_hole_diameter = 2.4;
layer_a_hole_x_offset = 5.65;  // from -X edge
layer_a_hole_y_offset = 4.3;   // from -Y edge
layer_a_oval_x_offset = 41.25;
layer_a_oval_y_offset = 17.65;
layer_a_oval_major = 3.5;      // X direction
layer_a_oval_minor = 2.3;      // Y direction

// Layer B parameters
// Lower right, floating bracket
layer_b_x = 12.45;  // X dimension
layer_b_y = 11.15;   // Y dimension
layer_b_height = wall_thickness;    // Z dimension (thickness)
layer_b_z_offset = 4.7;  // Z position
layer_b_hole_diameter = 0.7;
layer_b_hole_x_offset = 4.3;  // from +X edge
layer_b_hole_y_offset = 4;    // from -Y edge
layer_b_rect_x = 3;           // rectangle X dimension
layer_b_rect_y = 1;           // rectangle Y dimension
layer_b_rect_x_offset = 7;    // from +X edge
layer_b_rect_y_offset = 0;    // from -Y edge
layer_b_rect2_x = 2;          // rectangle 2 X dimension
layer_b_rect2_y = 2.8;        // rectangle 2 Y dimension
layer_b_rect2_x_offset = layer_b_rect2_x;   // from +X edge
layer_b_rect2_y_offset = 2.85; // from -Y edge
layer_b_rect3_x = 2.6;        // rectangle 3 X dimension
layer_b_rect3_y = 2.75;       // rectangle 3 Y dimension
layer_b_rect4_x = 5.5;        // rectangle 4 X dimension
layer_b_rect4_y = 5.25;       // rectangle 4 Y dimension

// Layer C parameters
layer_c_x = 38.55;            // X dimension
layer_c_y = 7.8;              // Y dimension (extends in -Y direction)
layer_c_height = 0.8;         // Z dimension (thickness)
layer_c_z_offset = 5;         // Z position
layer_c_x_offset = 8.4;       // X offset from origin
layer_c_y_offset = 30.15;     // Y offset from origin (top edge, extends -Y)
layer_c_corner_cut_x = 1.95;  // corner cutout X dimension
layer_c_corner_cut_y = 3.45;  // corner cutout Y dimension
layer_c_near_cut_x_offset = 2.9;  // near-edge cutout X offset
layer_c_near_cut_x = 32.55;       // near-edge cutout X size
layer_c_near_cut_y = 1.85;        // near-edge cutout Y size
layer_c_far_cut_x = 35.75;        // far-edge cutout X size
layer_c_far_cut_y = 2.75;         // far-edge cutout Y size
layer_c_far_cut_x_offset = (layer_c_x - layer_c_far_cut_x)/2;     // far-edge cutout X offset



// Tool C parameters
tool_c_x = 33;                    // X dimension
tool_c_y = 13.5;                  // Y dimension
tool_c_height = 0.8;              // Z dimension (thickness)
tool_c_z_offset = 5;              // Z position
tool_c_x_offset = 43.9;           // X offset from origin
tool_c_y_offset = 0.9;            // Y offset from origin
tool_c_near_left_cut_x = 2;       // near-left cutout X size
tool_c_near_left_cut_y = 10;    // near-left cutout Y size
tool_c_near_cut2_x = 2.6;         // second near cutout X size
tool_c_near_cut2_y = 2.45;        // second near cutout Y size
tool_c_far_cut_x = 1.45;          // far-edge cutout X size
tool_c_far_cut_y = 1.25;          // far-edge cutout Y size
tool_c_far_cut_x_offset = 3.2;    // far-edge cutout X offset
tool_c_far_right_cut_x = 22.55;   // far-right corner cutout X size
tool_c_far_right_cut_y = 0.6;     // far-right corner cutout Y size
tool_c_left_far_hole_diameter = 0.8;  // left-far corner hole diameter

// Tool D parameters
tool_d_x = 7.7;                   // X dimension
tool_d_y = 25.85;                 // Y dimension
tool_d_height = 0.8;              // Z dimension (thickness)
tool_d_z_offset = 5;              // Z position
tool_d_trap_near_x = 5.45;        // trapezoid near X size
tool_d_trap_far_x = 3.85;         // trapezoid far X size
tool_d_trap_y = 7;                // trapezoid Y size
tool_d_circle_diameter = 0.8;     // front-right circle diameter

// Wall A to B parameters
wall_a_to_b_x = wall_thickness;
wall_a_to_b_y = layer_b_y-layer_b_rect4_y;
wall_a_to_b_z = layer_b_z_offset + wall_thickness;

// Wall right mid parameters
wall_right_mid_x = wall_thickness;
wall_right_mid_y = 5.75;
wall_right_mid_z = 6.85;
wall_right_mid_y_offset = 10.8;  // near-right corner Y offset from origin

// Wall right key parameters
wall_right_key_x = wall_thickness;
wall_right_key_y = 1.8;
wall_right_key_z = 1.7;
wall_right_key_y_offset = 17.8;  // near-left corner Y offset from origin

// Wall right far parameters
wall_right_far_x = wall_thickness;
wall_right_far_y = 12.5;
wall_right_far_z = 9;

// Wall left A parameters
wall_left_a_x = wall_thickness;
wall_left_a_y = 29.6;
wall_left_a_z = 9;

// Wall left B parameters
wall_left_b_x = wall_thickness;
wall_left_b_y = 10.35;
wall_left_b_z = 9;
wall_left_b_x_offset = tool_d_x;

// Wall left C parameters
wall_left_c_x = wall_thickness;
wall_left_c_y = 12.25;
wall_left_c_z = 6.65;
wall_left_c_gap = 1.95;  // gap between far edge of C and near edge of B

// Wall left D parameters
wall_left_d_x = wall_thickness;
wall_left_d_y = tool_c_y - 2*tool_c_left_far_hole_diameter - tool_c_near_left_cut_y;
wall_left_d_z = 8.45;
wall_left_d_x_offset = tool_c_x_offset - tool_c_x;
wall_left_d_y_offset = tool_c_y + tool_c_y_offset - 0.8;  // far-left corner Y position

module tool_d(x, y, height, trap_near_x, trap_far_x, trap_y, circle_diameter) {
    union() {
        difference() {
            cube([x, y, height]);

            // Trapezoid cutout from near-left corner (-X, -Y)
            translate([-epsilon, -epsilon, -epsilon])
                linear_extrude(height = height + 2*epsilon)
                    polygon(points = [
                        [0, 0],              // near-left
                        [trap_near_x + epsilon, 0],   // near-right
                        [trap_far_x + epsilon, trap_y + epsilon],  // far-right
                        [0, trap_y + epsilon]         // far-left
                    ]);
        }

        // Circle centered on front-right corner (+X, -Y), shifted +Y by radius
        translate([x, circle_diameter/2, 0])
            cylinder(h = height, d = circle_diameter);
    }
}

module wall_a_to_b(x, y, z) {
    cube([x, y, z]);
}

module wall_right_mid(x, y, z) {
    cube([x, y, z]);
}

module wall_right_key(x, y, z) {
    cube([x, y, z]);
}

module wall_right_far(x, y, z) {
    cube([x, y, z]);
}

module wall_left_a(x, y, z) {
    cube([x, y, z]);
}

module wall_left_b(x, y, z) {
    cube([x, y, z]);
}

module wall_left_c(x, y, z) {
    cube([x, y, z]);
}

module wall_left_d(x, y, z) {
    cube([x, y, z]);
}

module layer_a(x, y, height, hole_diameter, hole_x_offset, hole_y_offset,
               oval_x_offset, oval_y_offset, oval_major, oval_minor) {
    difference() {
        cube([x, y, height]);

        // Hole relative to lower-left (-X, -Y) corner
        translate([hole_x_offset, hole_y_offset, -epsilon])
            cylinder(h = height + 2*epsilon, d = hole_diameter);

        // Oval cutout using two overlapping circles, long axis in X direction
        translate([oval_x_offset, oval_y_offset, -epsilon])
            hull() {
                translate([-(oval_major - oval_minor)/2, 0, 0])
                    cylinder(h = height + 2*epsilon, d = oval_minor);
                translate([(oval_major - oval_minor)/2, 0, 0])
                    cylinder(h = height + 2*epsilon, d = oval_minor);
            }
    }
}

module layer_b(x, y, height, hole_diameter, hole_x_offset, hole_y_offset,
               rect_x, rect_y, rect_x_offset, rect_y_offset,
               rect2_x, rect2_y, rect2_x_offset, rect2_y_offset,
               rect3_x, rect3_y,
               rect4_x, rect4_y) {
    difference() {
        cube([x, y, height]);

        // Hole relative to bottom-right (+X, -Y) corner
        translate([x - hole_x_offset, hole_y_offset, -epsilon])
            cylinder(h = height + 2*epsilon, d = hole_diameter);

        // Rectangle cutout relative to bottom-right (+X, -Y) corner
        translate([x - rect_x_offset, rect_y_offset - epsilon, -epsilon])
            cube([rect_x, rect_y + epsilon, height + 2*epsilon]);

        // Rectangle 2 cutout relative to bottom-right (+X, -Y) corner
        translate([x - rect2_x_offset, rect2_y_offset, -epsilon])
            cube([rect2_x + epsilon, rect2_y, height + 2*epsilon]);

        // Rectangle 3 cutout relative to top-right (+X, +Y) corner
        translate([x + epsilon, y + epsilon, -epsilon]) rotate([0,0,180])
            cube([rect3_x, rect3_y, height + 2*epsilon]);

        // Rectangle 4 cutout relative to top-left (-X, +Y) corner
        translate([0 - epsilon, y + epsilon, -epsilon]) rotate([0, 0, -90])
            cube([rect4_y, rect4_x, height + 2*epsilon]);
    }
}

module layer_c(x, y, height, corner_cut_x, corner_cut_y,
               near_cut_x_offset, near_cut_x, near_cut_y,
               far_cut_x_offset, far_cut_x, far_cut_y) {
    difference() {
        cube([x, y, height]);

        // Left-near corner cutout (-X, -Y)
        translate([-epsilon, -epsilon, -epsilon])
            cube([corner_cut_x, corner_cut_y, height + 2*epsilon]);

        // Right-near corner cutout (+X, -Y)
        translate([x - corner_cut_x, -epsilon, -epsilon])
            cube([corner_cut_x, corner_cut_y + epsilon, height + 2*epsilon]);

        // Near-edge cutout (-Y edge)
        translate([near_cut_x_offset, -epsilon, -epsilon])
            cube([near_cut_x, near_cut_y + epsilon, height + 2*epsilon]);

        // Far-edge cutout (+Y edge)
        translate([far_cut_x_offset, y - far_cut_y, -epsilon])
            cube([far_cut_x, far_cut_y + epsilon, height + 2*epsilon]);
    }
}

module tool_c(x, y, height, near_left_cut_x, near_left_cut_y, near_cut2_x, near_cut2_y,
              far_cut_x, far_cut_y, far_cut_x_offset,
              far_right_cut_x, far_right_cut_y,
              left_far_circle_diameter) {
    union() {
        difference() {
            cube([x, y, height]);

            // Near-left corner cutout (-X, -Y)
            translate([-epsilon, -epsilon, -epsilon])
                cube([near_left_cut_x+epsilon, near_left_cut_y, height + 2*epsilon]);

            // Second near cutout (from near-right edge of first cutout)
            translate([near_left_cut_x-epsilon, -epsilon, -epsilon])
                cube([near_cut2_x, near_cut2_y, height + 2*epsilon]);

            // Far-edge cutout (+Y edge)
            translate([far_cut_x_offset, y - far_cut_y, -epsilon])
                cube([far_cut_x, far_cut_y + epsilon, height + 2*epsilon]);

            // Far-right corner cutout (+X, +Y)
            translate([x - far_right_cut_x, y - far_right_cut_y, -epsilon])
                cube([far_right_cut_x + epsilon, far_right_cut_y + epsilon, height + 2*epsilon]);
        }

        // Circle centered on left-far corner (-X, +Y), shifted -Y by radius
        translate([0, y - left_far_circle_diameter/2, 0])
            cylinder(h = height, d = left_far_circle_diameter);

        // Circle at y-offset = near_left_cut_y + radius
        translate([0, near_left_cut_y + left_far_circle_diameter/2, 0])
            cylinder(h = height, d = left_far_circle_diameter);
    }
}

// Assembly
color([0.85, 0.75, 0.35]) {
    difference() {
        layer_a(layer_a_x, layer_a_y, layer_a_height,
                layer_a_hole_diameter, layer_a_hole_x_offset, layer_a_hole_y_offset,
                layer_a_oval_x_offset, layer_a_oval_y_offset, layer_a_oval_major, layer_a_oval_minor);

        // Cut through layer A using layer C's footprint
        translate([layer_c_x_offset, layer_c_y_offset - layer_c_y, -epsilon])
            layer_c(layer_c_x, layer_c_y, layer_a_height + 2*epsilon, layer_c_corner_cut_x, layer_c_corner_cut_y,
                    layer_c_near_cut_x_offset, layer_c_near_cut_x, layer_c_near_cut_y,
                    layer_c_far_cut_x_offset, layer_c_far_cut_x, layer_c_far_cut_y);

        // Cut through layer A using tool C's footprint
        translate([tool_c_x_offset - tool_c_x, tool_c_y_offset, -epsilon])
            tool_c(tool_c_x, tool_c_y, layer_a_height + 2*epsilon, tool_c_near_left_cut_x, tool_c_near_left_cut_y,
                   tool_c_near_cut2_x, tool_c_near_cut2_y,
                   tool_c_far_cut_x, tool_c_far_cut_y, tool_c_far_cut_x_offset,
                   tool_c_far_right_cut_x, tool_c_far_right_cut_y,
                   tool_c_left_far_hole_diameter);

        // Cut through layer A using tool D's footprint
        translate([0-epsilon, layer_a_y - tool_d_y+epsilon, -epsilon])
            tool_d(tool_d_x, tool_d_y, layer_a_height + 2*epsilon,
                   tool_d_trap_near_x, tool_d_trap_far_x, tool_d_trap_y,
                   tool_d_circle_diameter);
    }

    translate([layer_a_x - wall_thickness, 0, layer_b_z_offset])
        layer_b(layer_b_x, layer_b_y, layer_b_height,
                layer_b_hole_diameter, layer_b_hole_x_offset, layer_b_hole_y_offset,
                layer_b_rect_x, layer_b_rect_y, layer_b_rect_x_offset, layer_b_rect_y_offset,
                layer_b_rect2_x, layer_b_rect2_y, layer_b_rect2_x_offset, layer_b_rect2_y_offset,
                layer_b_rect3_x, layer_b_rect3_y,
                layer_b_rect4_x, layer_b_rect4_y);

    // Wall A to B - near-right corner aligned with layer A's near-right corner
    translate([layer_a_x - wall_a_to_b_x, 0, 0])
        wall_a_to_b(wall_a_to_b_x, wall_a_to_b_y, wall_a_to_b_z);

    // Wall right mid - aligned with right edge of layer A, shifted +Y by 10.7
    translate([layer_a_x - wall_right_mid_x, wall_right_mid_y_offset, 0])
        wall_right_mid(wall_right_mid_x, wall_right_mid_y, wall_right_mid_z);

    // Wall right key - aligned with right edge of layer A, shifted +Y by 17
    translate([layer_a_x - wall_right_key_x, wall_right_key_y_offset, 0])
        wall_right_key(wall_right_key_x, wall_right_key_y, wall_right_key_z);

    // Wall right far - far-right corner aligned with layer A's far-right corner
    translate([layer_a_x - wall_right_far_x, layer_a_y - wall_right_far_y, 0])
        wall_right_far(wall_right_far_x, wall_right_far_y, wall_right_far_z);

    // Wall left A - near-left corner aligned with layer A's near-left corner
    translate([0, 0, 0])
        wall_left_a(wall_left_a_x, wall_left_a_y, wall_left_a_z);

    // Wall left B - aligned with back edge of layer A, X-offset = tool_d_x
    translate([wall_left_b_x_offset, layer_a_y - wall_left_b_y, 0])
        wall_left_b(wall_left_b_x, wall_left_b_y, wall_left_b_z);

    // Wall left C - far edge is 1.95 from near edge of wall_left_b
    translate([wall_left_b_x_offset, layer_a_y - wall_left_b_y - wall_left_c_gap - wall_left_c_y, 0])
        wall_left_c(wall_left_c_x, wall_left_c_y, wall_left_c_z);

    // Wall left D - far-left corner at (tool_c_x_offset - tool_c_x, tool_c_y + tool_c_y_offset)
    translate([wall_left_d_x_offset, wall_left_d_y_offset - wall_left_d_y, 0])
        wall_left_d(wall_left_d_x, wall_left_d_y, wall_left_d_z);

}
