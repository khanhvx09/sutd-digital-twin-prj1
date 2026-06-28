Digital Twin Demo
=================

This project is a small Azure Digital Twins demo for a smart building. It can:

- upload DTDL models from `models/`
- create building, floor, and room twins
- run a simulator that generates sensor data and updates the room twins
- write simulator logs to `logs/simulator.log`

Project structure
-----------------

- `main.py` - CLI entrypoint
- `create_models.py` - uploads model JSON files to Azure Digital Twins
- `create_twins.py` - creates the building, floor, and room twins plus relationships
- `simulator.py` - runs the sensor simulator and updates twins
- `adt_client.py` - Azure Digital Twins client
- `config.py` - loads `ADT_URL` from environment variables
- `models/` - DTDL model files

Prerequisites
-------------

- Python 3.12+
- Azure Digital Twins instance
- Azure authentication set up locally, for example with Azure CLI login or `DefaultAzureCredential`

Environment variables
---------------------

Create a `.env` file in the project root and set:

```bash
ADT_URL=https://<your-instance>.api.<region>.digitaltwins.azure.net
```

Install dependencies
--------------------

```bash
uv sync
```

Initialize the demo
-------------------

This uploads the models first, then creates the twins and relationships.

```bash
uv run python main.py --init
```

Run the simulator
-----------------

This starts the loop that generates random sensor data and updates the room twins.

```bash
uv run python main.py --simulator
```

You can change the refresh interval with `--interval`:

```bash
uv run python main.py --simulator --interval 10
```

You can also run the simulator directly:

```bash
uv run python simulator.py --interval 10
```

What the simulator does
-----------------------

- `Meeting-Room` and `Office-Room` get random occupancy, humidity, and temperature values
- `Server-Room` stays cooler and always has zero occupancy
- if temperature is above 27, `acStatus` becomes `true`
- if occupancy is above 0, `lightStatus` becomes `true`

Logs
----

Simulator logs are written to:

```bash
logs/simulator.log
```

Console output still shows the room data with `print()` so you can watch the live updates while the log file captures simulator messages and errors.

Troubleshooting
--------------

- If model upload fails, check that `ADT_URL` is set correctly.
- If authentication fails, make sure your Azure credentials are available to `DefaultAzureCredential`.
- If twins are not updating, confirm the twins were created first with `--init`.

