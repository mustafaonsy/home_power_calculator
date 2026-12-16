# Home Power Calculator

A command-line tool written in Python for estimating the electrical load of a home. Manage a list of appliances interactively (add, edit, remove), then get statistics about the loads and a power summary: total active, reactive and apparent power, total current, and a warning if the current exceeds the circuit limit.

## Features

- Interactive menu to **add**, **edit** and **remove** appliances (name, power in watts, power factor)
- Starts with three sample appliances so you can try it immediately
- Load statistics: count, maximum, minimum, total, average, sorted list
- Power summary: active power (W), reactive power (VAR), apparent power (VA)
- Total current (A) with an overload warning against a configurable limit

## Requirements

- Python 3.8 or newer
- No external libraries (uses only the built-in `math` module)

## Usage

```bash
python home_power_calculator.py
```

Replace `home_power_calculator.py` with the name of the script file.

The program lists the current appliances and asks what to do:

```
Do you want to add, edit, or remove a load? (add/edit/remove/exit):
```

| Command  | What it does                                              |
|----------|-----------------------------------------------------------|
| `add`    | Asks for a name, power (W) and power factor               |
| `edit`   | Asks for an existing name, then the new power and factor  |
| `remove` | Removes an appliance by name                              |
| `exit`   | Stops editing and prints the results                      |

## Example

Running the program with the default appliances and typing `exit` gives:

| Appliance | Power (W) | Power factor |
|-----------|-----------|--------------|
| Fridge    | 200       | 0.85         |
| Heater    | 600       | 1.0          |
| AC        | 1500      | 0.85         |

```
---------------Statistics------------------
loads_power: [200.0, 600.0, 1500.0]
number_of_loads: 3
first_two_loads: [200.0, 600.0]
sorted_loads_descending: [1500.0, 600.0, 200.0]
max_load: 1500.0
min_load: 200.0
total_power: 2300.0
average_power: 766.67
total_power_consumption: 2300.0
---------------Power Summary------------------
Total active_power: 2300.0 W
Total reactive_power: 1053.57 VAR
Total apparent_power: 2529.82 VA
Total current: 11.82 A
Current is within limit of 16 A
```

## Configuration

| Setting       | Default | Meaning                                            |
|---------------|---------|----------------------------------------------------|
| `MAX_CURRENT` | 16      | Current limit (A) used for the overload warning    |
| `voltage`     | 220     | Supply voltage (V), a default argument of the calculation functions |

## How it works

For each appliance:

- Current: `I = P / (V × pf)`
- Reactive power: `Q = P × tan(acos(pf))`

For the whole home:

- Active power `P` = sum of the appliance powers
- Reactive power `Q` = sum of the appliance reactive powers
- Apparent power: `S = √(P² + Q²)`
- Total current = sum of the individual appliance currents

## Engineering notes

- The calculations assume a **single-phase** supply.
- The total current is the arithmetic sum of the appliance currents. This is a conservative estimate, because the currents are not in phase. The more exact value is `S / V`, which is about 11.50 A for the example above (the tool reports 11.82 A).
- This tool is an aid for quick estimates. Cable and breaker selection should follow the applicable electrical code and be reviewed by a qualified engineer.

## Known limitations

- No input validation yet: a non-numeric value, or a power factor of 0 or above 1, will stop the program with an error.
- Appliance data is not saved between runs.

## Possible improvements

- Input validation and error handling
- Saving and loading appliances from a CSV or Excel file
- Three-phase support
- Exporting the results as an Excel report

## Author

Electrical power engineer building tools for power and IoT automation.
