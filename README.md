# True Random Number Generator from Oscillator Jitter (EEE 3102)

A low-cost hardware true random number generator (TRNG) built from standard logic ICs for the EEE 3102 Digital Logic and Circuits Lab (project leaflet A6). A slow, jittery 555 clock samples a fast oscillator with a D flip-flop; a von Neumann corrector is intended to remove bias. An Arduino Uno only captures the bytes and sends them to a PC, where they are tested with NIST SP 800-22.

> **Status:** The hardware is built and 1 Mbit was captured for two fast-oscillator versions (RC and ring). Both runs **fail most NIST SP 800-22 tests** (see Results). The design is not yet a validated random source and must not be used for cryptography.

## How it works

```
Fast oscillator -> Sampler (74HC74) -> Corrector (von Neumann) -> Shift register (74HC595) -> Arduino Uno -> PC -> NIST tests
                        ^
              Jitter clock (NE555, ~1 kHz)
```

- **Jitter clock:** NE555 astable, R1 = R2 = 4.7 kOhm, C2 = 100 nF, about 1 kHz.
- **Fast oscillator:** version 1 uses a 74HC14 RC oscillator (about 1 MHz); version 2 uses a 74HC14 ring oscillator.
- **Sampler:** 74HC74 D flip-flop, each 555 rising edge records the fast oscillator state.
- **Corrector:** von Neumann rule on bit pairs (01 -> 0, 10 -> 1, 00/11 discarded), 74HC74 + 74HC86.
- **Output register:** 74HC595; its latch pulse marks a complete byte.
- **Capture:** Arduino Uno only reads the 595 outputs and sends bytes over USB serial. It never generates or alters bits.

### Arduino Uno connections

| 74HC595 | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | ST_CP (latch) |
|---|---|---|---|---|---|---|---|---|---|
| Arduino | D4 | D5 | D6 | D7 | D8 | D9 | D10 | D11 | D2 |

All ICs share the Arduino 5 V and GND. Do not use D0/D1 (USB serial).

## Repository contents

| Folder / file | Description |
|---|---|
| `arduino/Arduino_Code/Arduino_Code.ino` | Reads D4-D11 on each latch pulse (D2 interrupt) and sends one byte at 115200 baud |
| `python/Python_Data_Acquisition.py` | Reads bytes from the serial port and saves them to a `.bin` file |
| `simulation/RC_Oscillator.pdsprj` | Proteus project, RC fast oscillator |
| `simulation/Ring_Oscillator.pdsprj` | Proteus project, ring fast oscillator |
| `data/RC_Bitstream.bin` | 125,000 bytes (1 Mbit), RC oscillator version |
| `data/Ring_Bitstream.bin` | 125,000 bytes (1 Mbit), ring oscillator version |
| `NIST_Results/` | NIST SP 800-22 result files and result sheet |

## How to reproduce

1. Build the circuit and connect the Arduino Uno to the PC by USB.
2. Upload `Arduino_Code.ino` (Board: Arduino Uno). Keep the Serial Monitor closed.
3. In `Python_Data_Acquisition.py` set the COM port and output file name, then run:
   ```
   pip install pyserial
   python Python_Data_Acquisition.py
   ```
4. Run the NIST test suite (official STS 3.2.8):
   ```
   ./sts -v 0 -i 1 -S 1000000 -F r -s -w . data.bin
   cat result.txt
   ```
   A test passes when its p-value is at least 0.01.

## Results (NIST SP 800-22, 1 bitstream of 1,000,000 bits)

| Fast oscillator | Sub-tests passed | Passed tests |
|---|---|---|
| RC (`RC_Bitstream.bin`) | 25 / 188 | Discrete Fourier Transform, Linear Complexity |
| Ring (`Ring_Bitstream.bin`) | 26 / 188 | Linear Complexity |

For the ring run the share of ones is 57.3%, so strong bias remains. Replacing the oscillator did not change the outcome, so the cause is probably after the oscillator (sampler, corrector or capture) and is being investigated. Supply-voltage and temperature tests are not done yet.

## Licenses

- Hardware: CERN-OHL-S v2
- Documentation: CC BY 4.0
- Code: GPL-3.0

## Author

| Name | ID |
|---|---|
| Touhiduzzaman Khan Shihab | 23-54366-3 |
| Rudrajit Dey | 23-53358-3 |
| Nabial Nahin Sadnun | 24-56274-1 |
| Md. Shaharuk Rahman Shohag | 23-55366-3 |

EEE 3102 Digital Logic and Circuits Lab, Fall 2026-27. Instructor: Bishwajit Banik Pathik, Department of EEE, AIUB.
