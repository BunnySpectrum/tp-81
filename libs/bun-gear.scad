// Reusable gear module

module simple_gear(teeth, outer_diameter, tooth_height, thickness, active_teeth=[]) {
    D_o = outer_diameter;
    ep = 0.01;



    // g_a = 0.5*(D_o - D);        // addendum
    // g_b = 0.5*(D - root_dia);   // dedendum
    // tooth_height = g_a + g_b;
    //                0.5 * (D_o - D + D - root_dia)
    //                0.5 * (D_o - root_dia)
    root_dia = D_o - 2*tooth_height;

    tooth_width = (root_dia * PI) / (teeth * 2.5);

    difference() {
        union() {
            // Base circle
            //translate([0,0,-1])
            cylinder(h=thickness, d=root_dia+ep, $fn=100);


            // Teeth
            for (i = [0:teeth-1]) {
                // Only render tooth if active_teeth is empty (all teeth) or i is in the list
                if (len(active_teeth) == 0 || len(search(i, active_teeth)) > 0)
                rotate([0, 0, i * 360/teeth])
                translate([D_o/2 - tooth_height/2, 0, thickness/2])
                difference(){
                    cube([tooth_height, tooth_width, thickness], center=true);

                    translate([tooth_height/2, 0*tooth_width/4, -thickness/2 - ep])
                    rotate([0, 0, 45])
                    cube([tooth_width, tooth_width, thickness+ep*2], $fn=100);

                    translate([tooth_height/2, -tooth_width/2 - tooth_width, -thickness/2 - ep])
                    rotate([0, 0, 45])
                    cube([tooth_width, tooth_width, thickness+ep*2], $fn=100);
                }

            }
        }
    }
}

//simple_gear(teeth=36, outer_diameter=10, tooth_height=0.5, thickness=1);