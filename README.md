# SKY130 CMOS Differential Amplifier
## Analog Physical Layout, Verification and Parasitic Extraction

### Project Overview

Designed, implemented and verified the physical layout of a CMOS differential amplifier using the SkyWater SKY130 130 nm process design kit.

The project demonstrates a schematic-to-layout analog IC design workflow, including transistor-level simulation, physical layout, design rule checking (DRC), layout versus schematic (LVS), parasitic capacitance extraction and post-layout performance characterization.

### Design Specifications

| Parameter | Value |
|---|---|
| Technology | SKY130 130 nm CMOS |
| Supply Voltage | 1.8 V |
| Input Common-Mode Voltage | 0.9 V |
| Tail Bias Current | 100 uA |
| Output Load | 20 fF |
| NMOS Width / Length | 10 / 0.5 um |
| PMOS Width / Length | 20 / 0.5 um |
| Fingers per Transistor | 4 |
| Total Transistor Fingers | 16 |
| Simulation Corner | TT |
| Simulation Temperature | 27 C |

### Physical Layout

The amplifier consists of an NMOS differential input pair and a PMOS current-mirror active load.

Physical layout features include:

- Symmetric transistor placement
- Multi-finger MOSFET structures
- Guard rings and substrate contacts
- Well and bulk connections
- Multi-layer metal routing and vias
- External signal and power ports
- DRC debugging and correction

![Final Physical Layout](results/final_layout.png)

### Physical Verification

| Verification | Result |
|---|---|
| Design Rule Check (DRC) | Zero violations |
| Layout Versus Schematic (LVS) | Circuits match uniquely |
| Parasitic Capacitance Extraction | Completed |
| Post-Layout Simulation | Completed |

LVS verification was performed using Netgen at the PDK device abstraction level.

### Performance Characterization

DC operating-point and AC frequency-response simulations were performed before and after physical layout extraction under identical testbench conditions.

| Parameter | Pre-Layout | Post-Layout |
|---|---:|---:|
| Voltage Gain | 34.27 dB | 35.27 dB |
| -3 dB Bandwidth | 69.16 MHz | 38.47 MHz |
| Supply Current | 100 uA | 100 uA |
| Power Consumption | 180 uW | 180 uW |
| Output DC Voltage | 646.69 mV | 657.45 mV |

![Frequency Response](results/frequency_response.png)

Post-layout simulation demonstrated a bandwidth reduction of approximately 44.4%, while power consumption remained unchanged.

The observed performance differences reflect extracted parasitic capacitances and physical device geometry.

### Design Workflow

1. Transistor-level circuit design
2. Pre-layout DC and AC simulation
3. Multi-finger transistor generation
4. Symmetric device placement
5. Metal routing and bulk connections
6. Design rule verification
7. Layout versus schematic verification
8. Parasitic capacitance extraction
9. Post-layout simulation
10. Performance comparison

### Tools and Technologies

- Magic VLSI - Analog physical layout and DRC
- Netgen - LVS verification
- NGspice - Circuit simulation
- SKY130 PDK - CMOS process technology
- Python, NumPy and Matplotlib - Performance visualization
- Linux and Tcl - Layout automation

### Simulation

From the project root, with PDK_ROOT configured:

    ngspice -n -b simulation/pre_layout.spice
    ngspice -n -b simulation/post_layout.spice
    python3 results/plot_comparison.py

### Project Scope

This is an educational analog IC layout project.
Extraction includes parasitic capacitances rather than
full distributed interconnect RC extraction. The design
has not been fabricated or optimized for minimum area.

