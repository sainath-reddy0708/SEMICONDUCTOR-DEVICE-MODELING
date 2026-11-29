
# Semiconductor Device Modelling

## Description
A Python toolkit for modelling PN-junction diodes and
enhancement-mode MOSFETs. It calculates diode current,
identifies MOSFET operating regions, and estimates drain
current using analytical equations. Includes modular code,
sample data, unit tests, and documentation for semiconductor
device learning and analysis of basic electronic devices.

## Features
- PN-junction diode current calculation.
- MOSFET drain current calculation.
- MOSFET operating region identification.
- Input parameter validation.
- Automated test cases.
- Sample input and output files.
- Modular Python implementation.

## Technologies Used
- Python 3
- Mathematical Modelling
- Semiconductor Electronics
- Unit Testing
- Git and GitHub

## Repository Structure
```text
Semiconductor-Device-Modelling/
├── src/
│   ├── main.py
│   ├── algorithm.py
│   ├── utilities.py
│   └── project.py
├── tests/
│   └── test_project.py
├── data/
│   ├── sample_input.txt
│   └── sample_output.txt
├── docs/
│   └── working_principle.md
├── README.md
└── LICENSE
```

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Semiconductor-Device-Modelling.git
```

Navigate into the project:

```bash
cd Semiconductor-Device-Modelling
```

## Execution

Run the following command:

```bash
python src/main.py
```

## Testing

Execute the test cases:

```bash
python -m unittest discover -s tests -v
```

## Sample Results

### Diode Analysis
- Applied Voltage: 0.65 V
- Temperature: 300 K
- Diode Current: 0.0190 mA

### MOSFET Analysis
- Gate-Source Voltage: 5 V
- Drain-Source Voltage: 4 V
- Threshold Voltage: 2 V
- Drain Current: 4.5000 mA
- Operating Region: Saturation

## Applications
1. Semiconductor device characteristic analysis.
2. PN-junction diode behaviour study.
3. MOSFET operating region analysis.
4. Basic electronic circuit design education.
5. Understanding semiconductor device equations.

## Scope
- Develop a Python-based system to model PN-junction diode characteristics and calculate diode current under different voltage and temperature conditions.
- Analyse enhancement-mode MOSFET behaviour by calculating drain current and identifying cutoff, triode, and saturation operating regions using mathematical equations.

## Limitations
1. Uses simplified analytical device models.
2. Does not simulate advanced semiconductor physics.
3. Does not include temperature-dependent device parameters.
4. Does not account for MOSFET channel-length modulation.
5. Does not replace professional SPICE simulation tools.

## Author
Sainath Reddy

## Language
Python Programming language

## Domain
Electronics and Communication Engineering(ECE)

## License
Released under the MIT License.see LICENSE
