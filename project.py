
import math

BOLTZMANN = 1.380649e-23
ELECTRON_CHARGE = 1.602176634e-19


def diode_current(voltage, saturation_current, ideality_factor, temperature):
    """Calculate PN-junction diode current using Shockley's equation."""

    if saturation_current <= 0:
        raise ValueError("Saturation current must be positive.")

    if ideality_factor <= 0 or temperature <= 0:
        raise ValueError("Ideality factor and temperature must be positive.")

    thermal_voltage = (
        BOLTZMANN * temperature / ELECTRON_CHARGE
    )

    exponent = voltage / (
        ideality_factor * thermal_voltage
    )

    exponent = min(exponent, 100)

    current = saturation_current * math.expm1(exponent)

    return current


def mosfet_current(vgs, vds, threshold_voltage, k):
    """Calculate enhancement MOSFET drain current."""

    if k <= 0:
        raise ValueError("MOSFET parameter k must be positive.")

    if vgs < 0 or vds < 0:
        raise ValueError("Voltages must be non-negative.")

    if threshold_voltage < 0:
        raise ValueError("Threshold voltage must be non-negative.")

    if vgs <= threshold_voltage:
        return 0.0, "Cutoff"

    overdrive = vgs - threshold_voltage

    if vds < overdrive:
        current = k * (
            overdrive * vds - 0.5 * vds ** 2
        )
        region = "Triode"

    else:
        current = 0.5 * k * overdrive ** 2
        region = "Saturation"

    return current, region
