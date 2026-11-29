
from project import diode_current, mosfet_current


def calculate_diode(parameters):
    current = diode_current(
        parameters["diode_voltage"],
        parameters["saturation_current"],
        parameters["ideality_factor"],
        parameters["temperature"]
    )

    return {
        "diode_current": current,
        "diode_current_mA": current * 1000
    }


def calculate_mosfet(parameters):
    current, region = mosfet_current(
        parameters["vgs"],
        parameters["vds"],
        parameters["threshold_voltage"],
        parameters["k"]
    )

    return {
        "drain_current": current,
        "drain_current_mA": current * 1000,
        "operating_region": region
    }


def run_analysis(parameters):
    diode_results = calculate_diode(parameters)
    mosfet_results = calculate_mosfet(parameters)

    return {
        "diode": diode_results,
        "mosfet": mosfet_results
    }
