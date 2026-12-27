# Hatch listener: 3D-printable parts

Microphone holder for the incubator tray edge. Holds a 9.7 mm electret capsule facing the eggs without touching them. PETG; keep below the incubator air temperature limit of your filament.

**Status:** CAD available: drafted in OpenSCAD and rendered to STL. Not sliced, printed or fit-checked.

Source: `hatch.scad` (OpenSCAD 2021.01 or later). Board and sensor sizes are nominal: measure yours and edit the source before printing.

| File | Size X × Y × Z (mm) | Solid volume, before (cm³) | Revision 3 (cm³) | Saved |
|---|---|---|---|---|
| `stl/tray-clip.stl` | 22 × 49 × 26 | 5.7 | 4.8 | 16% |
| `stl/mic-cup.stl` | 25 × 16 × 14 | 2.5 | 2.4 | 2% |
| **All** | | 8.2 | 7.3 | 11% |

**Revision 3 (2026-12-18):** The tray clip legs taper and carry pointed windows (no support needed), and the arm has a rounded end; the mic cup's socket block is rounded and chamfered. Hole sizes and positions, seats, fits and overall sizes are unchanged; checked with `parts_check.json` (OasisAgritech parts checker). Solid volume is the plastic in a fully solid part; real prints use less with infill.

## Printing

- Stage 1, bench and demo: PLA+, indoors only. It softens at about 55–60 °C: never outdoors or in a barn, and never left in a parked vehicle or closed trunk in a warm climate.
- Stage 2, field trial, once the geometry is settled: ASA for sun and barns, or PETG for shade. Set `material_profile` to `ASA_FIELD` or `PETG_FIELD` and export again; the STL files are `PLA_BENCH`.
- Guide: https://oasisagritech.org/designs/print-guide/

3D view: https://oasisagritech.org/designs/hatch/

Licence: CERN-OHL-P-2.0 (hardware).
