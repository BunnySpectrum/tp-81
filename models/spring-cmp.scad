// Part: Compression Spring
// Quantity: 2
// Color: grey (metallic)
// Source: User specification (Length: 4.7mm, Diameter: 1.4mm, Wire: 0.25mm)

include <../libraries/BOSL2/std.scad>
include <../libraries/BOSL2/skin.scad>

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
    // Generate helix path using BOSL2
    helix_path = helix(h=body_len, r=body_rad, turns=turns);

    // Sweep a circular cross-section along the helix path
    path_sweep(circle(d=wire_diam), helix_path);
}

// Assembly
$fn = 32;  // Smooth curves for the helix (increased for smoother coil)

color("grey") {
    // Layer A: Compression spring body (positioned at origin)
    layer_a(overall_length, body_radius, wire_diameter, coil_pitch, coil_turns);
}
