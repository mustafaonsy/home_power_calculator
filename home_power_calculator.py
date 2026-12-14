# # 4.1. if Statements
# x = int(input("Please enter an integer: "))

# if x < 0:
#     x = 0
#     print('Negative changed to zero')
# elif x == 0:
#     print('Zero')
# elif x == 1:
#     print('Single')
# else:
#     print('More')

# # 4.2. for Statements¶
# # Measure some strings:
# words = ['cat', 'window', 'defenestrate']
# for w in words:
#     print(w, len(w))



# # Create a sample collection
# users = {'Hans': 'active', 'Éléonore': 'inactive', '景太郎': 'active'}

# # Strategy:  Iterate over a copy
# for user, status in users.copy().items():
#     if status == 'inactive':
#         del users[user]

# # Strategy:  Create a new collection
# active_users = {}
# for user, status in users.items():
#     if status == 'active':
#         active_users[user] = status

# print("active_users -> ", active_users)


# # # 4.3. The range() Function¶
# for i in range(5):
#     print(i)

# list(range(5, 10))
# list(range(0, 10, 3))
# list(range(-10, -100, -30))

# a = ['Mary', 'had', 'a', 'little', 'lamb']
# for i in range(len(a)):
#     print(i, a[i])

# sum(range(4))  # 0 + 1 + 2 + 3


# # 4.4. break and continue Statements
# # The break statement breaks out of the innermost enclosing for or while loop:
# for n in range(2, 10):
#     for x in range(2, n):
#         if n % x == 0:
#             print(f"{n} equals {x} * {n//x}")
#             break
# # ---------------------------------else clause--------------------------------------------
# for num in range(2, 10):
#     if num % 2 == 0:
#         print(f"Found an even number {num}")
#         continue
#     print(f"Found an odd number {num}")

#     for n in range(2, 10):
#     for x in range(2, n):
#         if n % x == 0:
#             print(n, 'equals', x, '*', n//x)
#             break
#     else:
#         # loop fell through without finding a factor
#         print(n, 'is a prime number')
# # ----------------------------------------------------------------------------------------------


# # ---------------------------------4.6. pass Statements-----------------------------------------
# while True:
#     pass  # Busy-wait for keyboard interrupt (Ctrl+C)

# class MyEmptyClass:
#     pass

# def initlog(*args):
#     pass   # Remember to implement this!

# # ---------------------------------4.7. match Statements----------------------------------------
# def http_error(status):
#     match status:
#         case 400:
#             return "Bad request"
#         case 404:
#             return "Not found"
#         case 418:
#             return "I'm a teapot"
#         case _:
#             return "Something's wrong with the internet"


#         case 401 | 403 | 404:
#           return "Not allowed"

# # point is an (x, y) tuple
# match point:
#     case (0, 0):
#         print("Origin")
#     case (0, y):
#         print(f"Y={y}")
#     case (x, 0):
#         print(f"X={x}")
#     case (x, y):
#         print(f"X={x}, Y={y}")
#     case _:
#         raise ValueError("Not a point")

# # ---------------------------------example----------------------------------------
# voltage = 220

# homePower = {"Refrigerator": (200, .85), "Iron heater": (400, 1), "Conditioner": (1500, .85), "Heater": (600, 1)} #W
# totalPower = 0
# for equip, (power, pf) in homePower.items():
#     totalPower += power
#     print (equip," Current = \t", round((power / voltage / pf), 2), " A")

# print ('Total Home power = \t' ,totalPower / 1000, "KW")



# # # ---------------------------------example----------------------------------------
# home_voltage = 220
# def calc_current (power_w, voltage, pf):
#     return power_w / (voltage * pf)

# home_power = {"Refrigerator": (200, .85), "Iron heater": (400, 1), "Conditioner": (1500, .85), "Heater": (600, 1)} #W
# total_power = 0
# total_current = 0

# for x_equip, (x_power, x_pf) in home_power.items():
#     current = calc_current(x_power, home_voltage, x_pf)
#     total_current += current
#     total_power += x_power
#     print (x_equip," Current = \t", round(current, 2), " A")

# print ('Total Home power = \t' ,total_power / 1000, "KW")
# print ('Total Home current = \t' ,round(total_current, 2), " A")

# if total_current > 16:
#     print("Warning: total current exceeds 16 A")
# else:
#     print("Current is within limit")



# # ---------------------------------example----------------------------------------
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