// Part: Snap Ring (C-ring style) - Small
// Quantity: 2
// Color: silver


epsilon = 0.001;
$fn = 32;

// Layer A: Main ring body with gap
layer_a_outer_diameter = 3.0;
layer_a_inner_diameter = 1.85;  // Scaled from large version (2.65 × 0.6977)
layer_a_thickness = 0.28;  // Scaled from large version (0.4 × 0.6977)
layer_a_gap_width = 0.94;  // Scaled from large version (1.35 × 0.6977)

// Bump parameters (inward-extending features)
layer_a_bump_center_length = 0.35;  // Scaled from large version (0.5 × 0.6977)
layer_a_bump_center_width = 0.56;   // Scaled from large version (0.8 × 0.6977)


// Derived measurements
layer_a_wall_thickness = (layer_a_outer_diameter - layer_a_inner_diameter) / 2;  // (3.0 - 1.85) / 2 = 0.575

module layer_a(outer_diameter, inner_diameter, thickness, gap_width, bump_center_length, bump_center_width) {
    // Derived values from parameters
    inner_radius = inner_diameter / 2;
    gap_depth = outer_diameter / 2 + epsilon;
    bump_height = thickness;  // Coplanar with ring

    union() {
        // Base ring with gap
        difference() {
            // Base ring
            cylinder(h = thickness, d = outer_diameter);

            // Inner hole
            translate([0, 0, -epsilon])
                cylinder(h = thickness + 2*epsilon, d = inner_diameter);

            // Gap cut-out - rectangular slot extending from outer edge through center
            translate([0, -gap_width/2, -epsilon])
                cube([gap_depth, gap_width, thickness + 2*epsilon]);
        }

        // Bump 1: Opposite side of gap (180° from gap center)
        translate([-inner_radius, -bump_center_width/2, 0])
            cube([bump_center_length, bump_center_width, bump_height]);
    }
}

// Assemble the part
color("silver")
    layer_a(
        layer_a_outer_diameter,
        layer_a_inner_diameter,
        layer_a_thickness,
        layer_a_gap_width,
        layer_a_bump_center_length,
        layer_a_bump_center_width
    );
