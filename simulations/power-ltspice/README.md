# RTE-40 CAN Logger — LTspice power-supply simulations

Reference model for a **30–51 V battery input**. The circuit connections and output-side component population were taken from Altium through MCP. Each `.cir` file runs independently and loads `models.lib` from the same directory. The results were generated with LTspice 26.0.1.

## Reference topology

- **EN/UVLO** connects to the R83/R87 divider and C113. R84 supplies **HVBIAS**, which C111 decouples.
- **PVCC** feeds VCC through a 1 Ω resistor. C112 decouples PVCC and C118 decouples VCC. **EXTBIAS** connects to the 5 V rail.
- R79 connects **MODE** to the **VCC** net of IC17 in the reference model.
- C114 and C115 provide **2 × 100 µF, 63 V** downstream of L5. C120 and C121 provide **2 × 100 µF, 63 V** in the R90 damping branch. The model includes the MLCCs and the FB2/FB3 filters.

## Scenarios

| File | Scenario |
|---|---|
| `01_hotplug_51V.cir` | 51 V hot-plug with a 1 µs rise time. Measures input current, `VIN_SAFE`, `VIN_FILTERED`, and energy dissipated in R90 with the converters disabled. |
| `02_hotplug_51V_bounce.cir` | Hot-plug through a longer wiring harness with simulated contact bounce. |
| `03_start_51V_20ms_loadstep.cir` | 20 ms input ramp and a load step on the CM4 and auxiliary rails. |
| `04_start_30V_5ms_loadstep.cir` | 5 ms input ramp at the lower end of the supply range. |
| `05_start_30V_cold_loadstep.cir` | −20 °C scenario with higher ESR and source impedance. |
| `06_input_filter_30V_ac.cir`, `07_input_filter_51V_ac.cir` | Small-signal input-filter response at 30 V and 51 V. |

Open a `.cir` file in LTspice, select **Run**, then open **View → SPICE Error Log**. The saved results are in [transient_results.csv](transient_results.csv) and [filter_ac_db.csv](filter_ac_db.csv). [The 51 V startup plot](start_51V_20ms_loadstep.png) shows the waveforms from scenario 03.

## Assumptions and limitations

Cable resistance and inductance, battery impedance, loads, and some capacitance and parasitic parameters are scenario assumptions. The model includes MLCC DC bias, ESR and ESL, L4/L5 saturation, and a VDMOS approximation for QP2. F2 is modelled as a resistor. Its trip time and the BMS limits depend on the actual hardware.

The startup and load-step scenarios use averaged behavioural models for the converters. The results identify points to check on the PCB, particularly 5 V at the CM4 and 1V05A after FB3. Switching ripple, phase margin, and EMI require further measurements or suitable manufacturer models.
