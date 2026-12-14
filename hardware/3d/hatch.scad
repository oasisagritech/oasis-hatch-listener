// Hatch listener: microphone holder for the incubator tray edge
// CAD drafted and rendered to STL. Not sliced or printed. Licence: CERN-OHL-P-2.0.
// Holds a 9.7 mm electret capsule facing the eggs without touching them. PETG; keep below the incubator air temperature limit of your filament.
include <oasis_lib.scad>
part = "all";  // "all" or one of: tray-clip, mic-cup
tray_t = 3;
module tray_clip() {
  difference() { cube([22, tray_t + 8, 26]); translate([-1, 4, -1]) cube([30, tray_t + 0.4, 21]); }
  translate([8, tray_t + 6, 22]) cube([6, 40, 4]);
}
module mic_cup() {
  difference() {
    union() { cylinder(d=16, h=14); translate([4, -5, 0]) cube([13, 10, 8]); }
    translate([0,0,3]) cylinder(d=9.9, h=20);
    translate([0,0,-1]) cylinder(d=3, h=6);
    translate([9, -3.15, 2]) cube([10, 6.3, 4.3]);      // push-fit socket for the clip arm
  }
}

if (part == "tray-clip") tray_clip();
if (part == "mic-cup") mic_cup();
if (part == "all") {
  translate([0, 0, 0]) tray_clip();
  translate([50, 20, 0]) mic_cup();
}
