"""Terminal entrypoint for this project.
Verify input, loads the model, translates prompt into a valid function call with
constrained decoding and outputs the result.
"""

from __future__ import annotations

import argparse
from pathlib import Path

DEFAULT_FUNCTIONS = Path("data/input/functions_definition.json")
DEFAULT_INPUT = Path("data/input/function_calling_tests.json")
DEFAULT_OUTPUT = Path("data/output/function_calling_results.json")

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Map natural-language prompts to schema-valid function calls."
    )
    parser.add_argument(
        "--functions_definition",
        type=Path,
        default=DEFAULT_FUNCTIONS,
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=DEFAULT_INPUT,
        help="Path to the prompts JSON (default: %(default)s).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="Path to write results JSON (default: %(default)s).",
    )
    return parser.parse_args()

def main() -> None:
    args = parse_args()
    print(args)


if __name__ == "__main__":
    main()
