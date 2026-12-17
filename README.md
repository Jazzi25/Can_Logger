# RTE-40 CAN Logger

Embedded hardware design for a three-channel CAN data logger on a 30–51 V battery supply. The design combines an STM32F413 for CAN acquisition with a Raspberry Pi Compute Module 4 for higher-level processing and connectivity.

| Subsystem | Design |
| --- | --- |
| CAN | Three Classical CAN channels with split termination, common-mode chokes, and ESD protection |
| Compute | STM32F413 and Raspberry Pi Compute Module 4, with hardware control of CM4 power from the STM32 |
| Connectivity | Gigabit Ethernet, USB, and an M.2 B-key interface for a cellular modem |
| Power | 30–51 V battery input, 5 V main supply, and local regulation for the modem and peripherals |

## Power-supply analysis

The [input-filter study](simulations/input-filter-ltspice/README.md) compares nine capacitor configurations and six damping resistances. The working schematic uses C126 and C131 with a 220 mΩ damping resistor.

The LTspice study covers battery hot-plug at 51 V, startup at both ends of the input range, load steps, a −20 °C scenario, and the input filter’s small-signal response. In the simulated 51 V hot-plug case with contact bounce, the peak reached **63.6 V before the input filter** and **52.6 V at the buck converter input**. These values come from the reference model, with the converters disabled for that test.

[Simulation setup and results](simulations/power-ltspice/README.md) · [Transient data](simulations/power-ltspice/transient_results.csv) · [51 V startup waveform](simulations/power-ltspice/start_51V_20ms_loadstep.png)

## Design records

The [December 2026 Altium snapshot](archive/altium-2026-12-05/README.md) provides a reference copy of the hardware design. The working schematic, PCB, and revision history are maintained in Altium.
