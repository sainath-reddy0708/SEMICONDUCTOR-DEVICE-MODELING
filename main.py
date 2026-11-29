
import os

from algorithm import run_analysis
from utilities import (
    read_input,
    validate_parameters,
    format_results
)


def main():
    base_dir = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )

    input_file = os.path.join(
        base_dir, "data", "sample_input.txt"
    )

    output_file = os.path.join(
        base_dir, "data", "sample_output.txt"
    )

    try:
        parameters = read_input(input_file)

        validate_parameters(parameters)

        results = run_analysis(parameters)

        output = format_results(results)

        print(output)

        with open(output_file, "w") as file:
            file.write(output + "\n")

        print("\nResults saved successfully.")

    except (ValueError, OSError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
