import math

MAX_CURRENT = 16  # Maximum current in amperes

def calc_current(power_w, voltage=220, pf=1):
    return power_w / (voltage * pf)

def home_appliances(loads):

    user_input = input("Do you want to add, edit, or remove a load? (add/edit/remove/exit): ").lower()
    if user_input == "exit":
        return False
        
    elif user_input == "add":
        add_load = input("Enter the load name: ")
        if add_load in loads:
            print(f"The load '{add_load}' is already in the list.")
        else:
            loads[add_load] = (float(input(f"Enter the power rating for '{add_load}' in watts: ")), float(input(f"Enter the power factor for '{add_load}': ")))

    elif user_input == "edit":
        editable_load = input("Enter the load name to edit: ")
        if editable_load in loads:
            new_power = float(input(f"Enter the new power rating for '{editable_load}' in watts: "))
            new_pf = float(input(f"Enter the new power factor for '{editable_load}': "))
            loads[editable_load] = (new_power, new_pf)
        else:
            print(f"The load '{editable_load}' is not in the list.")
    elif user_input == "remove":
        removable_load = input("Enter the load name to remove: ")
        if removable_load in loads:
            del loads[removable_load]
        else:
            print(f"The load '{removable_load}' is not in the list.")
        
    else:
        print("Invalid option.")

    return True

def get_power_summary(loads, voltage=220):
    active_power = sum(power for power, _ in loads.values())
    reactive_power = sum(power * math.tan(math.acos(pf)) for power, pf in loads.values())
    apparent_power = math.hypot(active_power, reactive_power)
    current = sum(calc_current(power, voltage, pf) for power, pf in loads.values())
    return {
        "Total active_power": (round(active_power, 2)),
        "Total reactive_power": (round(reactive_power, 2)),
        "Total apparent_power": (round(apparent_power, 2)),
        "Total current": (round(current, 2))
    }

def get_stats(loads):
    powers = [power for power, _ in loads.values()]
    if not powers:
        return 0
    stats = {
        "loads_power": powers,
        "number_of_loads": len(powers),
        "first_two_loads": powers[:2],
        "sorted_loads_descending": sorted(powers, reverse=True),
        "max_load": max(powers),
        "min_load": min(powers),
        "average_power": round(sum(powers) / len(powers), 2),
        "total_power_consumption": sum(powers)
    }
    return stats



def main():        
    loads = {"Fridge": (200.0, .85), "Heater": (600.0, 1.0), "AC": (1500.0, 0.85)}

    print("---------------Home Appliances------------------")
    while True:
        for load, (power, pf) in loads.items():
            print(f"{load}: Power = {power} W, Power Factor = {pf}")
        if not home_appliances(loads):
            break
        
    print("---------------Statistics------------------")
    stats = get_stats(loads)
    if stats:
        for key, value in stats.items():
            print(f"{key}: {value}")
    else:
        print("No loads available to calculate statistics.")


    print("---------------Power Summary------------------")
    if not loads:
        print("No loads available to calculate power summary.")
    else:
        power_summary = get_power_summary(loads)
        print(f"Total active power: {power_summary['Total active_power']} W")
        print(f"Total reactive power: {power_summary['Total reactive_power']} VAR")
        print(f"Total apparent power: {power_summary['Total apparent_power']} VA")
        print(f"Total current: {power_summary['Total current']} A")

        if power_summary["Total current"] > MAX_CURRENT:
            raise ValueError(f"Warning: total current exceeds {MAX_CURRENT} A")
        else:
            print(f"Current is within limit of {MAX_CURRENT} A")

if __name__ == "__main__":
    main()