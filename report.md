# Digital Twin Demo Report

## 1. Project Overview

This project is a small Azure Digital Twins demonstration for a smart building. The system models a simple building hierarchy, creates digital twin instances in Azure Digital Twins, and runs a Python simulator to generate sensor data for room-level monitoring. The goal is to show how physical building behavior can be represented in a digital environment and updated continuously using rule-based logic.

The project has three main parts:

1. `create_models.py` uploads DTDL model definitions from the `models/` folder.
2. `create_twins.py` creates the actual digital twins and their relationships.
3. `simulator.py` generates random sensor values and updates the room twins in Azure Digital Twins.

The entrypoint `main.py` coordinates the workflow. With `--init`, it creates the models and twins. With `--simulator`, it starts the simulation loop.

## 2. Digital Twin Model

The data model follows a simple building structure:

- **Building**: the top-level twin that contains one or more floors.
- **Floor**: a middle-level twin that contains rooms.
- **Room**: the lowest-level twin that stores sensor and control properties.

The DTDL model files are:

- `models/Building.json`
- `models/Floor.json`
- `models/Room.json`

The model relationship is hierarchical. `Building` contains `Floor`, and `Floor` contains `Room`. This structure makes the model easy to understand and suitable for visualizing in Azure Digital Twins Explorer.

The room twin contains the following properties:

- `temperature`
- `humidity`
- `occupancy`
- `acStatus`
- `lightStatus`

These properties are enough to demonstrate a basic smart-building scenario where environmental data is sensed and control states are updated automatically.

## 3. Simulation Logic

The simulator generates random sensor data for three room twins:

- `Meeting-Room`
- `Office-Room`
- `Server-Room`

The simulation is intentionally simple and follows these rules:

- If the room is `Server-Room`, the temperature is kept lower and occupancy is always zero.
- For other rooms, temperature, humidity, and occupancy are randomized within realistic ranges.
- If temperature is greater than 27, `acStatus` becomes `true`.
- If occupancy is greater than 0, `lightStatus` becomes `true`.

Each simulation cycle creates a patch and sends it to Azure Digital Twins using `update_digital_twin`. The simulator runs continuously with a configurable interval, and console output remains visible through `print()` while operational logs are written to `logs/simulator.log`.

## 4. Assumptions

The implementation is based on a few practical assumptions:

1. **Single building demo**: The system models only one building, one floor, and three rooms. This keeps the example small and easy to explain.
2. **Static twin names**: The simulator updates twins named `Meeting-Room`, `Office-Room`, and `Server-Room`. These twins must already exist before the simulator runs.
3. **Simple rules**: The control logic is intentionally basic. `acStatus` depends only on temperature, and `lightStatus` depends only on occupancy.
4. **Immediate updates**: The simulator sends direct patch updates to Azure Digital Twins rather than batching or buffering readings.
5. **Environment-based configuration**: The Azure Digital Twins endpoint is read from `ADT_URL` in the environment.
6. **Azure authentication available locally**: The code assumes `DefaultAzureCredential` can authenticate on the machine running the project.

These assumptions are reasonable for a demo and make the project easier to run and present.

## 5. Design Choices

The project uses a modular structure so each step is easy to understand:

- model upload is separated from twin creation
- twin creation is separated from simulation
- logging is separated from console output

This design keeps the code simple and helps with debugging. The use of Azure Digital Twins Explorer also makes the relationships and property updates visible in real time.

Another important design choice is to keep the rule engine lightweight. The current version is enough to demonstrate a smart-building workflow without adding unnecessary complexity. If needed, the model can be extended later with more properties such as CO2, fan status, or motion sensors.

## 6. Limitations and Future Improvements

The current solution is a demo and has a few limitations:

- the sensor data is randomly generated rather than coming from real devices
- the rule engine is hardcoded in Python instead of being configurable
- there is no persistence layer outside Azure Digital Twins
- the simulation does not yet include advanced analytics or prediction

Possible future improvements include:

- adding more sensor properties such as CO2 and fan control
- making the rule thresholds configurable from a file or UI
- adding charts or dashboards for historical data
- simulating multiple floors and more rooms
- connecting real IoT devices instead of random data generation

## 7. Conclusion

This project demonstrates the core workflow of a digital twin system: define models, create twins, generate telemetry, apply rules, and observe updates in Azure Digital Twins Explorer. Although the implementation is intentionally small, it captures the main ideas behind smart-building digital twins and provides a good foundation for future expansion.
