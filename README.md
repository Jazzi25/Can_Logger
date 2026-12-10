# RTE-40 CAN Logger

I designed the RTE-40 CAN Logger around a Raspberry Pi Compute Module 4 and an STM32F413. The carrier board includes three CAN interfaces, a cellular modem slot, and a power supply designed for a 30–51 V battery input.

This is my project archive. It documents the hardware design and the analyses behind it. I maintain the working schematic, PCB, and revision history in Altium.

## Project materials

- [Power-supply simulations in LTspice](simulations/power-ltspice/README.md) — reproducible models, battery hot-plug and startup scenarios, load-step tests, input-filter analysis, and exported results.
- [Altium design snapshot](archive/altium-2026-12-05/README.md) — a reference copy of the hardware design from 5 December 2026.
