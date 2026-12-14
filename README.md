# Home Power Calculator

A command-line tool written in Python that calculates the electrical load of a home from a list of appliances. Enter each appliance's power and power factor, and the tool reports the current drawn by each one, the total active, reactive and apparent power, and the total current, with a warning if it exceeds the circuit limit.

## Features

- Interactive input: add as many appliances as you need and type `done` to finish
- Per-appliance current (A)
- Total active power (kW), reactive power (kvar) and apparent power (kVA)
- Total current (A)
- Overload warning when the total current exceeds the configured limit

## Requirements

- Python 3.8 or newer
- No external libraries (uses only the built-in `math` module)

## Usage

```bash
python home_power_calculator.py
```

Replace `home_power_calculator.py` with the name of your script file.

The tool then asks for the name, power (in watts) and power factor of each appliance:

```
Enter equipment name (or 'done' to finish): Refrigerator
Enter power consumption (in watts) for Refrigerator: 200
Enter power factor for Refrigerator: 0.85
...
Enter equipment name (or 'done' to finish): done
```

## Example

Input appliances:

| Appliance    | Power (W) | Power factor |
|--------------|-----------|--------------|
| Refrigerator | 200       | 0.85         |
| Iron heater  | 400       | 1            |
| Conditioner  | 1500      | 0.85         |
| Heater       | 600       | 1            |

Output:

```
Refrigerator  Current =  1.07  A
Iron heater  Current =  1.82  A
Conditioner  Current =  8.02  A
Heater  Current =  2.73  A
----------------------------------------------------------------------------
Total Home active power =  2.7 KW
Total Home reactive power =  1.05 KVAR
Total Home apparent power =  2.9 KVA
Total Home current =  13.64  A
Current is within limit
```

## Configuration

Two constants at the top of the script can be changed:

| Constant       | Default | Meaning                                  |
|----------------|---------|------------------------------------------|
| `HOME_VOLTAGE` | 220     | Single-phase supply voltage (V)          |
| `MAX_CURRENT`  | 16      | Current limit for the warning (A)        |

## How it works

For each appliance:

- Current: `I = P / (V × pf)`
- Reactive power: `Q = P × tan(acos(pf))`

For the whole home:

- Apparent power: `S = √(P² + Q²)`
- Total current: the sum of the individual appliance currents

## Engineering notes

- The calculations assume a **single-phase** supply.
- The total current is the arithmetic sum of the appliance currents. This is a conservative estimate, because the currents are not in phase. A more exact value is `S / V` (about 13.17 A for the example above).
- This tool is an aid for quick estimates. Cable and breaker selection should follow the applicable electrical code and be reviewed by a qualified engineer.

## Possible improvements

- Input validation (non-numeric values, power factor outside 0 to 1)
- Reading appliances from a CSV or Excel file
- Three-phase support
- Exporting the results to an Excel report

## Author

Moustafa Onsy 
Electrical power engineer.
