import math

HOME_VOLTAGE = 220
MAX_CURRENT = 16

def get_home_equipments():
    home_equipments = []
    equipment = input("Enter equipment name (or 'done' to finish): ")
    while equipment.lower() != 'done':
        power = float(input(f"Enter power consumption (in watts) for {equipment}: "))
        pf = float(input(f"Enter power factor for {equipment}: "))
        home_equipments.append((equipment, power, pf))
        equipment = input("Enter equipment name (or 'done' to finish): ")
    return home_equipments
    
def calc_current (power_w, voltage, pf):
    return power_w / (voltage * pf)

total_home_active_power = 0
total_home_reactive_power = 0
total_home_apparent_power = 0
total_home_current = 0

equipments = get_home_equipments()

for x_equip, x_power, x_pf in equipments:
    current = calc_current(x_power, HOME_VOLTAGE, x_pf)
    total_home_current += current
    total_home_active_power += x_power
    total_home_reactive_power += x_power * math.tan(math.acos(x_pf))
    print (x_equip," Current = \t", round(current, 2), " A")

total_home_apparent_power = math.sqrt(total_home_active_power**2 + total_home_reactive_power**2)

print("----------------------------------------------------------------------------")
print ('Total Home active power = \t', round(total_home_active_power / 1000, 2), "KW")
print ('Total Home reactive power = \t', round(total_home_reactive_power / 1000, 2), "KVAR")
print ('Total Home apparent power = \t', round(total_home_apparent_power / 1000, 2), "KVA")
print ('Total Home current = \t', round(total_home_current, 2), " A")

if total_home_current > MAX_CURRENT:
    print(f"Warning: total current exceeds {MAX_CURRENT} A")
else:
    print("Current is within limit")

print("Thank you for using the Home Power Calculator!")
print("--------------------------------Goodbye!-----------------------------------")
