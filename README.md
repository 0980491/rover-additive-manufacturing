# R.O.V.E.R.: additive manufacturing for a competition excavation rover

Design for additive manufacturing (DfAM) of a remotely operated rover that digs and carries
material, built for the **ASME IAM3D R.O.V.E.R.** challenge. I was the team's **Additive
Manufacturing / DfAM engineer**. I decided what gets printed, in which material and how, designed
the printable interfaces between subsystems, and validated the load-bearing printed parts.

*Proyecto 4, the capstone design course of Mechanical Engineering at Universidad de los Andes,
2026. Team of seven.*

<p align="center">
  <img src="media/rover-front.jpg" height="360" alt="The final rover, front view: rocker-bogie wheels, the pink scoop on its lead-screw lift and the blue electronics box">
  <img src="media/rover-iso.jpg" height="360" alt="The final rover from an angle">
</p>

## The rover

The challenge asks for a rover that fits in a 30.48 cm cube and, in 5 minutes on a 2.43 m sand
course, digs up rocks and metal pieces and drops them in a central container. The operator drives
only through a first-person camera, from a booth with no view of the course. The whole score is
multiplied by the fraction of non-exempt parts that are 3D-printed, so every part that isn't
printed lowers it.

- **Mobility:** six-wheel rocker-bogie, with TPU tyres on printed rims.
- **Excavation:** a belly-type scoop on a carriage that a NEMA17 lifts along a Tr8 lead screw,
  tipped by a servo through a connecting rod.
- **FPV:** a camera on a servo mount.
- **Chassis:** a printed two-deck box that carries the electronics.

<p align="center">
  <img src="media/scoop-test.gif" height="300" alt="Bench test of the excavation unit: the servo tips the scoop">
  <img src="media/scoop-carriage-1.jpg" height="300" alt="The scoop carriage on its guide rods">
  <img src="media/tyres.jpg" height="300" alt="Printed TPU tyres">
</p>

## Material strategy

Materials were assigned by function, and every part except four couplings and two guide rods is
FDM-printed:

| Material | Infill | Used for | Why |
|---|---|---|---|
| PETG | 50 % gyroid | scoop support / NEMA17 carriage, connecting rod, servo horn | the parts that carry the lifting and tipping loads |
| PLA | 20 % gyroid | chassis, rocker-bogie legs, motor supports, rims, scoop | redesigned and reprinted many times; loads don't need PETG |
| TPU | 60 % concentric | tyres | grip and impact absorption |
| CNC steel | — | 4 motor–wheel couplings, 2 guide rods | where printed parts reached a material limit (below) |

**Additive ratio: 56 of 62 parts, 90.3 %**, above the 80 % the course requires. It dropped from
93.8 % because of the metal couplings: we chose a reliable joint over a higher ratio.

## Design changes driven by test failures

Every change below started from a measured failure or a test observation:

| Problem | Change | Effect |
|---|---|---|
| The all-printed rack-and-pinion lift (below) loaded the small stepper motors too much: one motor shaft broke | NEMA17 on a Tr8 lead screw, with guide rods on the sides | A simpler lift with no printed gear mesh to tune |
| Printed motor–wheel couplings fractured at the nut slot, the thinnest section | Thicker PETG body; nut embedded during a print pause instead of a slot | Fractures 2 → 0 over 6 couplings, but they still slipped on the motor shaft |
| PETG still slipped on the motor shaft: a material limit | CNC metal shaft extension (Ø 12.7 × 43 mm, set screw) and a bearing in the rocker-bogie leg | Slip eliminated; the wheel load now goes into the leg and the motor only transmits torque |
| FEM peak at the sharp arm–base corner of the scoop support | 5 mm fillet | Peak stress 52 → 30 MPa (−42 %) |
| NEMA17 cables weren't modelled in the CAD | Cheap PLA test print of the new carriage before the PETG one | Clash found before spending PETG |
| Under load the NEMA17 cables hit the chassis | Cable guide integrated in the printed carriage | Cables routed away from the chassis |
| The coupling set screw couldn't be reached once assembled | Access hole in the motor support | Tighten without disassembly |
| The chassis–excavation support bent slightly | Thickened from 8 to 12 mm, same outline | Bending reduced |
| The NEMA17 body occasionally hit the chassis during the lift | Motor rotated sideways on the carriage | Interference removed |

### Motor–wheel coupling

<p align="center">
  <img src="media/coupling_v1.png" width="32%" alt="Coupling version 1 CAD with a lateral nut slot">
  <img src="media/coupling_v2.png" width="32%" alt="Coupling version 2 CAD with an embedded nut">
  <img src="media/coupling_v2_printed.jpg" width="32%" alt="Printed coupling version 2 on a gear motor">
</p>
<p align="center">
  <img src="media/shaft_extension.png" width="45%" alt="Final CNC steel motor-shaft extension">
  <img src="media/joint_section.png" width="45%" alt="Section of the final joint: motor, shaft extension and bearing in the leg">
</p>

Three printed versions either fractured or slipped. The lesson is that a printed part
transmitting torque through a small contact on a motor shaft is at a material limit. The final
joint moves that contact to steel and moves the wheel load onto a bearing in the leg.

## Excavation, first version: an all-printed rack and pinion

I designed, printed and tested the first excavation mechanism. The aim was a lift in which
everything except the motors is printed, to keep the additive ratio as high as possible.

<p align="center">
  <img src="media/rack-v1-cad.jpg" height="300" alt="CAD of the first excavation unit: the scoop between two vertical racks, each driven by a printed gear train">
  <img src="media/rack-v1-on-rover.jpg" height="300" alt="The first excavation unit mounted on the rover for a fit check">
  <img src="media/rack-v1-test.gif" height="300" alt="Bench test: the printed rack running between the printed gears">
</p>

- **Mechanism:** the scoop rides on two printed racks, one on each side. On each side a small
  28BYJ-48 geared stepper (ULN2003 driver) moves the rack through a printed gear train of 17, 9
  and 17 teeth, 19.5 mm between centres. The gears turn on ball bearings pressed into their hubs.
- **Gears designed for printing:** module 1.5 mm and a 25° pressure angle instead of the usual
  20°. That gives thicker tooth roots, which resist bending better, and avoids undercut on gears
  with few teeth. The 17-tooth gears have a 25.5 mm pitch diameter. The lift force was sized as
  F = m·g·(μ + a/g)·FS/η.
- **Print orientation:** the gears print lying flat, so the tooth profile lies in the layer
  plane. The racks print flat with the teeth up and the long axis along the bed.
- **Fit:** the first print didn't mesh as designed, so I iterated the clearance between the
  teeth (0.2 and 0.4 mm of backlash) until it did.

<p align="center">
  <img src="media/rack-v1-parts.jpg" height="300" alt="The printed parts of the first excavation unit: scoop, racks, gears and the stepper drivers">
  <img src="media/rack-v1-steppers.jpg" height="300" alt="The scoop with the two small stepper motors and their drivers">
  <img src="media/rack-v1-gear-train.jpg" height="300" alt="Close-up of the printed gear train with its bearings">
</p>

**Why it was replaced:** under load there was too much tension between the small motors and the
gear train, and one motor shaft broke. Small geared steppers aren't built to take that load on
their shaft, and the printed mesh needed careful fitting. The team replaced it with a NEMA17
driving a Tr8 lead screw, with guide rods on the sides: simpler, and with no printed gear mesh to
tune. Its printed carriage is the scoop support analysed below.

## FEM of the scoop support

The scoop support (the carriage that holds the NEMA17 and the scoop pivots) is the most loaded
printed part.

<p align="center">
  <img src="media/fea_fillet_comparison.png" width="48%" alt="Stress at the arm–base corner before and after the 5 mm fillet">
  <img src="media/fem_scoop_support_final.png" width="48%" alt="Maximum principal stress in the final support, operating and stalled-servo cases">
</p>

- **Geometry:** the final support as printed, converted from STL to a hexahedral voxel mesh,
  with a mesh-convergence study.
- **Material:** PETG at 50 % gyroid. The stiffness is scaled to the infill (E = 1.39 GPa), and
  the strengths come from printed specimens: 18.7 MPa in the layer plane, 11.5 MPa between layers.
- **Load cases:** normal operation (21.6 N) and a stalled servo (63 N), plus a modal check
  (first natural frequency ≈ 46 Hz).
- **Operation:** 15.2 MPa at the arm junction (SF 1.2) and 6.6 MPa away from it (SF 2.8). The
  inter-layer stress at the junction is 9.4 MPa against an 11.5 MPa strength (SF 1.2), and the
  pivot deflects 1.0 mm.
- **Stalled servo:** 35.4 MPa at the junction (SF 0.5). That is beyond what printed PETG can
  take, so instead of a heavier part the servo's travel is limited in software, using the
  kinematic model.

<p align="center">
  <img src="media/excavation_redesign_support.png" width="45%" alt="CAD of the redesigned scoop support">
  <img src="media/excavation_redesign_assembly.png" width="25%" alt="CAD of the excavation assembly on its guide rods">
</p>

## Manufacturing plan

Each part has a defined process, material, infill, orientation and DfAM criterion. All the
printed parts together come to about 162 h of printing and 1.7 kg of filament, estimated from the
CAD volumes because print times weren't logged. Some examples:

| Part | Material | Orientation | DfAM criterion |
|---|---|---|---|
| Scoop support / NEMA17 carriage | PETG 50 % | base on the bed | R5 fillets; NEMA17 mount and cable guide integrated |
| Connecting rod | PETG 50 % | flat | filament along the load; 693 bearing seats with a 1 mm lip |
| Rocker-bogie leg | PLA 20 % | on its side | keeps bending in the layer plane |
| Motor support | PLA 20 % | fewest supports | bearing seat; access hole for the set screw |
| Rim | PLA 20 % | axis vertical | stiffer redesign, fixed to the metal coupling |
| Tyre | TPU 60 % concentric | axis vertical | thin wall: the perimeters set the stiffness |
| Chassis body | PLA 20 % | base on the bed | two-deck box; bearing seats for the rocker pivots |
| Top cover | PLA 20 % | flat | sliding lid with 0.4 mm clearance |

### DfAM and DfMA lessons

- **Validate in cheap material first.** Checking interfaces with a PLA print caught fit problems
  before spending PETG.
- **Orient for the load.** Keep the main stresses in the layer plane: the connecting rod lies
  flat with the filament along the load, and the legs print on their side.
- **Fillets beat material.** One 5 mm fillet cut the peak stress by 42 % at the old support's
  corner. The coupling with a nut slot broke exactly at the slot, so the slot went away.
- **Know the material limit.** After three printed couplings still slipped, the joint moved to
  metal.
- **Consolidate parts.** The NEMA17 mount and the cable guide are part of the carriage, and the
  bearing seat is part of the leg.
- **Design for assembly.** Nuts are embedded during a print pause, subassemblies are built
  separately, and access holes are placed where tools need to reach.

## Repository

| Path | Contents |
|---|---|
| `cad/` | STEP files of the parts from my additive-manufacturing work: couplings, shaft extension, rim, tyre, scoop support, chassis–excavation support, connecting rod, servo horn |
| `cad/rack-and-pinion-v1/` | STL files of the first excavation drive: 17-tooth gear, 9-tooth idler and a rack segment (module 1.5) |
| `code/actuator.py` | Serial test tool for the NEMA17 lead-screw actuator (moves in millimetres) |
| `media/` | Photos, CAD captures, FEM results and test footage |

## Team

Team 3: Dilan Fandiño, Steven Moreno, Sergio Oliveros, Camilo Perea, David Puentes, Tomás
Ramírez and Carlos Tovar. Professor: Alejandro Marañón, PhD.

The FEM runs and the actuator test tool were done with AI assistance. The material strategy,
the first excavation mechanism, the design changes and the manufacturing were my own work.
