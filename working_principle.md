
# Working Principle – Semiconductor Device Modelling

## 1. Introduction
Semiconductor Device Modelling uses mathematical equations
to analyze the electrical behavior of semiconductor devices.

## 2. PN-Junction Diode Modelling
The diode current is calculated using the Shockley diode equation.

I = Is * (exp(Vd / (n * Vt)) - 1)

Where:
- I = Diode current
- Is = Reverse saturation current
- Vd = Applied diode voltage
- n = Ideality factor
- Vt = Thermal voltage

## 3. MOSFET Modelling
The enhancement-mode MOSFET model identifies three operating regions.

### Cutoff Region
Vgs <= Vth

Drain current is zero in the ideal model.

### Triode Region
Vgs > Vth and Vds < Vgs - Vth

Id = k[(Vgs - Vth)Vds - Vds²/2]

### Saturation Region
Vgs > Vth and Vds >= Vgs - Vth

Id = (k/2)(Vgs - Vth)²

## 4. Execution Process
1. Read device parameters from the input file.
2. Validate the input parameters.
3. Calculate diode current.
4. Determine the MOSFET operating region.
5. Calculate MOSFET drain current.
6. Display and save the simulation results.

## 5. Conclusion
This project demonstrates basic semiconductor device
characteristics using Python-based mathematical models.
