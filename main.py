import argparse

from create_models import create_models
from create_twins import create_twins
from simulator import run_simulator


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Digital Twin demo entrypoint")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--init", action="store_true", help="Create models and twins")
    group.add_argument("--simulator", action="store_true", help="Run the simulator")
    parser.add_argument(
        "--interval",
        type=int,
        default=60,
        help="Simulator interval in seconds",
    )
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.init:
        create_models()
        create_twins()
        return

    if args.simulator:
        run_simulator(interval=args.interval)


if __name__ == "__main__":
    main()
