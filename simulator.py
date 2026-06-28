import argparse
import logging
import random
import time
from pathlib import Path
from datetime import datetime

from azure.core.exceptions import ResourceNotFoundError

from adt_client import adt_client


LOG_DIR = Path(__file__).resolve().parent / "logs"
LOG_FILE = LOG_DIR / "simulator.log"


def setup_logging() -> logging.Logger:
    LOG_DIR.mkdir(exist_ok=True)

    logger = logging.getLogger("digital_twin_simulator")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    if not logger.handlers:
        file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
        file_handler.setLevel(logging.INFO)
        file_handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
        logger.addHandler(file_handler)

    return logger


LOGGER = setup_logging()


ROOMS = [
    "Meeting-Room",
    "Office-Room",
    "Server-Room",
]


def generate_sensor_data(room_name: str) -> dict:
    if room_name == "Server-Room":
        temperature = random.randint(20, 28)
        humidity = random.randint(40, 60)
        occupancy = 0
    else:
        temperature = random.randint(22, 32)
        humidity = random.randint(45, 80)
        occupancy = random.randint(0, 10)

    return {
        "temperature": temperature,
        "humidity": humidity,
        "occupancy": occupancy,
    }


def apply_rules(data: dict) -> dict:
    temp = data.get("temperature", 0)
    occ = data.get("occupancy", 0)

    data["acStatus"] = temp > 27
    data["lightStatus"] = occ > 0

    return data


def update_room(room_name: str, data: dict):
    patch = [
        {"op": "replace", "path": "/temperature", "value": data["temperature"]},
        {"op": "replace", "path": "/humidity", "value": data["humidity"]},
        {"op": "replace", "path": "/occupancy", "value": data["occupancy"]},
        {"op": "replace", "path": "/acStatus", "value": data["acStatus"]},
        {"op": "replace", "path": "/lightStatus", "value": data["lightStatus"]},
    ]

    try:
        adt_client.update_digital_twin(room_name, patch)
        LOGGER.info("Updated twin %s: %s", room_name, data)
    except ResourceNotFoundError:
        LOGGER.error("Twin not found: %s", room_name)
    except Exception as e:
        LOGGER.exception("Failed to update twin %s: %s", room_name, e)


def run_simulator(interval: int = 60):
    LOGGER.info("Starting simulator (interval=%ss)", interval)
    try:
        while True:
            now = datetime.now().isoformat(sep=" ", timespec="seconds")
            print("=" * 60)
            print(f"[{now}] Running simulator iteration...")
            for room in ROOMS:
                sensor = generate_sensor_data(room)
                sensor = apply_rules(sensor)
                update_room(room, sensor)
                print(room)
                print(sensor)
            time.sleep(interval)
    except KeyboardInterrupt:
            LOGGER.info("Simulator stopped by user")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the Digital Twin simulator")
    parser.add_argument(
        "--interval",
        type=int,
        default=60,
        help="Simulator interval in seconds",
    )
    args = parser.parse_args()
    run_simulator(interval=args.interval)
