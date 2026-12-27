
import argparse


def parse_arguments(args=None):
    """
    Parse command-line arguments for the Business Analytics Engine.
    """

    parser = argparse.ArgumentParser(
        description="Business Analytics Engine"
    )

    parser.add_argument(
        "--mode",
        choices=["business", "retail"],
        default="business",
        help="Select analysis mode: business or retail"
    )

    return parser.parse_args(args)
