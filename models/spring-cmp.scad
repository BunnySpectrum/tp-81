// Part: Compression Spring
// Quantity: 2
// Color: grey (metallic)
// Source: User specification (Length: 4.7mm, Diameter: 1.4mm, Wire: 0.25mm)

epsilon = 0.001;

// Overall dimensions
overall_length = 4.7;
body_diameter = 1.4;

// Wire properties
wire_diameter = 0.25;
body_radius = body_diameter / 2;  // 0.7mm
wire_radius = wire_diameter / 2;  // 0.125mm

// Coil properties
// For compression springs, pitch should allow for compression
// Typical pitch = 1.2 to 1.5 times wire diameter for good strength
coil_pitch = wire_diameter * 1.3;  // 0.25 * 1.3 = 0.325mm
coil_turns = overall_length / coil_pitch;  // 4.7 / 0.325 = ~14.46 turns

// Layer A: Helical compression spring body
module layer_a(body_len, body_rad, wire_diam, pitch, turns) {
    w_rad = wire_diam / 2;

    // Helical coil using parametric approach with sphere-hull for smooth wire
    for (i = [0 : $fn]) {
        angle = i * 360 * turns / $fn;
        z = i * body_len / $fn;
        x = body_rad * cos(angle);
        y = body_rad * sin(angle);

        if (i < $fn) {
            angle_next = (i + 1) * 360 * turns / $fn;
            z_next = (i + 1) * body_len / $fn;
            x_next = body_rad * cos(angle_next);
            y_next = body_rad * sin(angle_next);

            hull() {
                translate([x, y, z])
                    sphere(d = wire_diam, $fn = 12);
                translate([x_next, y_next, z_next])
                    sphere(d = wire_diam, $fn = 12);
            }
        }
    }
}

// Assembly
$fn = 180;  // Smooth curves for the helix (increased for smoother coil)

color("grey") {
    // Layer A: Compression spring body (positioned at origin)
    layer_a(overall_length, body_radius, wire_diameter, coil_pitch, coil_turns);
}
