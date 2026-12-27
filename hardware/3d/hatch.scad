// Hatch listener: microphone holder for the incubator tray edge
// CAD drafted and rendered to STL. Not sliced or printed. Licence: CERN-OHL-P-2.0.
// Holds a 9.7 mm electret capsule facing the eggs without touching them. PETG; keep below the incubator air temperature limit of your filament.
// Revision 3 (2026-12-18): tapered clip legs with pointed windows (print without support), rounded arm end;
// mic cup with rounded, chamfered socket block. Tray slot, arm section, capsule bore and socket are unchanged.
include <oasis_lib.scad>
part = "all";  // "all" or one of: tray-clip, mic-cup
tray_t = 3;
module ext_y(y0, y1) { translate([0, y1, 0]) rotate([90, 0, 0]) linear_extrude(height = y1 - y0) children(); }
module tray_clip() {
  difference() {
    // side profile: legs taper from 22 mm at the top to 18 mm at the bed, rounded top corners
    ext_y(0, tray_t + 8) offset(r=1) offset(delta=-1) polygon([[2, 0], [20, 0], [22, 17], [22, 26], [0, 26], [0, 17]]);
    translate([-1, 4, -1]) cube([30, tray_t + 0.4 + 2*mat_fit, 21]);
    // pointed windows through both legs (64-degree roof: no bridging)
    ext_y(-1, tray_t + 9) hull() { translate([11, 7.8]) circle(r=4.5); translate([11, 16.5]) circle(r=0.5); }
  }
  hull() {                                                      // arm to the mic cup, rounded end
    translate([8, tray_t + 6, 22]) cube([6, 1, 4]);
    translate([8, tray_t + 6 + 37, 22]) cube([6, 1, 4]);
    translate([11, tray_t + 6 + 37, 22]) cylinder(d=6, h=4);
  }
}
module mic_cup() {
  difference() {
    union() {
      hull() { cylinder(r=7.4, h=0.6); translate([0, 0, 0.6]) cylinder(d=16, h=12.8); cylinder(r=7.4, h=14); }
      translate([4, -5, 0]) rbox_soft(13, 10, 8, 2, ch=0.4, top=0.8);
    }
    translate([0,0,3]) cylinder(d=9.9, h=20);
    translate([0,0,-1]) cylinder(d=3, h=6);
    translate([9, -3.15, 2]) cube([10, 6.3, 4.3]);      // push-fit socket for the clip arm
  }
}

mat_scale() if (part == "tray-clip") tray_clip();
mat_scale() if (part == "mic-cup") mic_cup();
mat_scale() if (part == "all") {
  translate([0, 0, 0]) tray_clip();
  translate([50, 20, 0]) mic_cup();
}
