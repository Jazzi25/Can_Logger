# RTE-40 CAN Logger — symulacje zasilania w LTspice

Model referencyjny dla wejścia z akumulatora **30–51 V**. Połączenia i obsadę wyjściową pobrano z Altium MCP. Wymagania dla topologii IC17 przyjętej w modelu są poniżej. Każdy plik `.cir` jest samodzielnym scenariuszem wczytującym `models.lib` z tego samego katalogu. Wyniki zapisano w LTspice 26.0.1.

## Topologia referencyjna

- **EN/UVLO** jest połączony z dzielnikiem R83/R87 oraz C113. **HVBIAS** jest zasilane przez R84 i odsprzęgnięte przez C111.
- **PVCC** zasila VCC przez rezystor 1 Ω. C112 odsprzęga PVCC, a C118 odsprzęga VCC. **EXTBIAS** pobiera napięcie z szyny 5 V.
- R79 łączy **MODE** z siecią pinu **VCC** IC17.
- Za L5 są C114/C115 **2 × 100 µF/63 V**. C120/C121 **2 × 100 µF/63 V** pracują w gałęzi tłumiącej z R90. Kondensatory MLCC i filtry FB2/FB3 są uwzględnione.

## Scenariusze

| Plik | Zakres |
|---|---|
| `01_hotplug_51V.cir` | Szybkie podanie 51 V z narastaniem 1 µs. Pomiar prądu wejścia, `VIN_SAFE`, `VIN_FILTERED` i energii w R90 przy wyłączonych stopniach mocy. |
| `02_hotplug_51V_bounce.cir` | Wpięcie przez dłuższą wiązkę i model odbić styku. |
| `03_start_51V_20ms_loadstep.cir` | Rampa 20 ms i skok obciążenia CM4 oraz gałęzi pomocniczych. |
| `04_start_30V_5ms_loadstep.cir` | Rampa 5 ms na dolnym krańcu zakresu zasilania. |
| `05_start_30V_cold_loadstep.cir` | Scenariusz −20 °C, większe ESR i impedancja źródła. |
| `06_input_filter_30V_ac.cir`, `07_input_filter_51V_ac.cir` | Charakterystyka małosygnałowa filtra wejściowego przy dwóch polaryzacjach. |

Otwórz wybrany plik `.cir` w LTspice, wybierz **Run**, a następnie **View → SPICE Error Log**. Zapisane pomiary są w `transient_results.csv` i `filter_ac_db.csv`. `start_51V_20ms_loadstep.png` pokazuje przebiegi scenariusza 03.

## Założenia i ograniczenia

Rezystancja i indukcyjność przewodu, impedancja akumulatora, obciążenia oraz część parametrów pojemności i pasożytów są założeniami scenariuszy. Model uwzględnia DC bias MLCC, ESR/ESL, nasycenie L4/L5 i aproksymację VDMOS QP2. F2 jest modelowany rezystancyjnie. Czas jego zadziałania i ograniczenia BMS wymagają danych z konkretnego układu.

W analizach rozruchu pod obciążeniem stopnie mocy są uśrednione behawioralnie. Wyniki wskazują punkty do pomiaru na płytce, zwłaszcza 5 V przy CM4 i 1V05A za FB3. Weryfikacja rzeczywistych tętnień przełączania, marginesu fazy i EMI wymaga dalszych pomiarów lub odpowiednich modeli producentów.
