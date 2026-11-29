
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


## Working Principle

The Semiconductor Device Modelling project uses Python-based mathematical equations to analyse the electrical characteristics of PN-junction diodes and enhancement-mode MOSFETs.

1. Input Parameter Collection
- Accepts diode voltage, saturation current, ideality factor, and temperature.
- Accepts MOSFET gate-source voltage, drain-source voltage, threshold voltage, and device parameter.
- Reads input values from a sample input file.

 2. PN-Junction Diode Modelling
- Uses the Shockley diode equation to calculate diode current.
- Determines the relationship between applied voltage and diode current.
- Considers saturation current, ideality factor, and thermal voltage.

Shockley Diode Equation:

I = Is [exp(Vd / nVt) - 1]

Where:
- I = Diode current
- Is = Reverse saturation current
- Vd = Applied diode voltage
- n = Ideality factor
- Vt = Thermal voltage

3. MOSFET Modelling
- Uses gate-source voltage and threshold voltage to determine the operating region.
- Calculates drain current based on the MOSFET operating region.
- Identifies three operating regions.

Cutoff Region:
- Occurs when VGS <= Vth.
- The ideal MOSFET drain current is zero.

Triode Region:
- Occurs when VGS > Vth and VDS < VGS - Vth.
- The MOSFET operates in the linear region.

Saturation Region:
- Occurs when VGS > Vth and VDS >= VGS - Vth.
- The MOSFET operates in the saturation region.

 4. Data Processing
- Validates all input parameters.
- Performs diode and MOSFET calculations.
- Determines device operating conditions.
- Organizes calculated values into structured results.

 5. Output Generation
- Displays diode current in amperes and milliamperes.
- Displays MOSFET drain current.
- Identifies the MOSFET operating region.
- Saves the simulation results in sample_output.txt.

 6. Testing and Verification
- Uses Python Unittest to verify mathematical calculations.
- Tests diode current at zero and forward voltage.
- Tests MOSFET cutoff, triode, and saturation conditions.

 7. Final Result
The system provides a basic software-based analysis of semiconductor device characteristics. It helps users understand diode behaviour, MOSFET operating regions, and fundamental semiconductor modelling concepts using Python.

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
