
def read_input(filename):
    parameters = {}

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            if "=" not in line:
                raise ValueError("Invalid input line: " + line)

            key, value = line.split("=", 1)

            parameters[key.strip()] = float(value.strip())

    return parameters


def validate_parameters(parameters):
    required = [
        "diode_voltage",
        "saturation_current",
        "ideality_factor",
        "temperature",
        "vgs",
        "vds",
        "threshold_voltage",
        "k"
    ]

    for key in required:
        if key not in parameters:
            raise ValueError("Missing parameter: " + key)

    if parameters["saturation_current"] <= 0:
        raise ValueError("Saturation current must be positive.")

    if parameters["temperature"] <= 0:
        raise ValueError("Temperature must be positive.")

    if parameters["ideality_factor"] <= 0:
        raise ValueError("Ideality factor must be positive.")

    if parameters["k"] <= 0:
        raise ValueError("MOSFET parameter k must be positive.")


def format_results(results):
    diode = results["diode"]
    mosfet = results["mosfet"]

    output = [
        "SEMICONDUCTOR DEVICE MODELLING RESULTS",
        "--------------------------------------",
        "",
        "PN-JUNCTION DIODE",
        "Diode Current: {:.6f} A".format(
            diode["diode_current"]
        ),
        "Diode Current: {:.4f} mA".format(
            diode["diode_current_mA"]
        ),
        "",
        "MOSFET ANALYSIS",
        "Drain Current: {:.6f} A".format(
            mosfet["drain_current"]
        ),
        "Drain Current: {:.4f} mA".format(
            mosfet["drain_current_mA"]
        ),
        "Operating Region: {}".format(
            mosfet["operating_region"]
        )
    ]

    return "\n".join(output)
