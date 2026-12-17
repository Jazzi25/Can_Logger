# RTE-40 input filter · LTspice 26.0.1

The 17 December 2026 study compares nine combinations of 100 µF, 63 V electrolytics downstream of L5. The first number counts C126 and C127 directly across the converter input. The second counts C131 and C132 behind the damping resistor. The working Altium schematic uses **1+1** with C126, C131 and 220 mΩ. The archived Altium snapshot predates this change.

## Results

| Population | Highest converter input | Highest resistor pulse energy |
| --- | ---: | ---: |
| 2+2 | 55.73 V | 105.9 mJ |
| 1+1 | 61.27 V | 49.1 mJ |
| 0+2 | 60.30 V | 138.8 mJ |

These are separate maxima over ten simulated 51 V input events. The 1+1 case leaves just 1.73 V below the C126 voltage rating. Verify hot-plug behavior, resistor pulse capability, fuse I²t and voltage at the CM4 on hardware. The averaged converter model predicted about 4.747 V at the CM4 during the 30 V load-step test. The result is too close to the 4.75 V limit to establish compliance.

Download [Raport.html](Raport.html) and open it locally for interactive plots and assumptions in Polish. The [comparison table](porownanie.csv) covers all nine populations. Detailed results cover [input events](impuls.csv), [AC response](ac.csv), [constant-power steps](stopien.csv), [converter loads](obciazenie.csv) and [resistor selection](rezystor.csv).

## Reproduce the study

Open a circuit from [decks](decks) in LTspice with models.lib alongside it. Start with H01_B1D1.cir for nominal hot-plug, F01_B1D1.cir for the 61.27 V case, or T04_B1D1.cir for the 30 V load step. The 171 circuits include convergence checks. The matching logs preserve solver output. The passive filter, harness and behavioral power stages are approximations. See the report for the full scenario key and model limitations.

For a complete rerun on Windows, use Python 3 with NumPy and set LTEXE to the LTspice executable if installed outside the default per-user directory. Run these commands from this folder. The batch creates local waveform files and regenerates the result tables, report and ZIP.

```powershell
python run.py "*"
python measure.py
python package.py
```

The measurement script should report an empty MISSING list. The [earlier supply study](../power-ltspice/README.md) uses older reference designators and a different damping resistance.
