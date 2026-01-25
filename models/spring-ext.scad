// Part: Extension Spring
// Quantity: 1
// Color: Silver (metallic)
// Source: User specification (Overall: 5.2mm, Body: 2.5mm, Diameter: 1.35mm)

epsilon = 0.001;

// Overall dimensions
overall_length = 5.2;
body_length = 2.5;
body_diameter = 1.35;
hook_total_length = overall_length - body_length;  // 5.2 - 2.5 = 2.7mm
hook_length_each = hook_total_length / 2;  // 1.35mm per hook

// Wire properties
wire_diameter = 0.18;  // Reasonable for a spring this size
body_radius = body_diameter / 2;  // 0.675mm
wire_radius = wire_diameter / 2;  // 0.09mm

// Coil properties
coil_pitch = 0.25;  // Tight spacing for extension spring
coil_turns = body_length / coil_pitch;  // 2.5 / 0.25 = 10 turns

// Hook properties
hook_diameter = body_diameter * 0.7;  // Hooks slightly smaller than body
hook_radius = hook_diameter / 2;

// Layer A: Bottom hook (extends downward in -Z)
module layer_a(hook_len, hook_rad, wire_diam) {
    w_rad = wire_diam / 2;

    rotate([0, 90, 0]) {  // Rotate to YZ plane
        // Hook as a curved loop extending upward
        translate([-hook_rad, 0, 0])
        rotate_extrude(angle = 320)
            translate([hook_rad, 0, 0])
                circle(d = wire_diam, $fn = 12);
    }

}

// Layer B: Coiled spring body
module layer_b(body_len, body_rad, wire_diam, pitch, turns) {
    w_rad = wire_diam / 2;

    // Helical coil using parametric approach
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

// Layer C: Top hook (extends upward in +Z, in YZ plane)
module layer_c(hook_len, hook_rad, wire_diam) {
    w_rad = wire_diam / 2;

    rotate([0, 90, 0]) {  // Rotate to YZ plane
        // Hook as a curved loop extending upward
        translate([-hook_rad, 0, 0])
        rotate_extrude(angle = 320)
            translate([hook_rad, 0, 0])
                circle(d = wire_diam, $fn = 12);
    }
}

// Assembly
$fn = 180;  // Smooth curves for the helix (increased for smoother coil)

color("silver") {
    // Layer A: Bottom hook (at origin, extends downward)
    translate([0, 0, -hook_length_each + hook_radius])
        layer_a(hook_length_each, hook_radius, wire_diameter);

    // Layer B: Spring body (stacked at origin)
    layer_b(body_length, body_radius, wire_diameter, coil_pitch, coil_turns);

    // Layer C: Top hook (stacked above body)
    translate([0, 0, body_length])
        layer_c(hook_length_each, hook_radius, wire_diameter);
}
