# Aircraft Performance Calculator

# Input Values 
fuel_capacity = float(input("Enter fuel capacity (gallons): "))
fuel_consumption_rate = float(input("Enter fuel consumption rate (gallons per hour): "))
true_air_speed = float(input("Enter true air speed (knots): "))
payload = float(input("Enter payload (pounds): "))
fuel_weight = float(input("Enter fuel weight (pounds): "))

print("\nEnter two moment values (pound-feet):")
moment1 = float(input("Moment 1: "))
moment2 = float(input("Moment 2: "))
moment_list = [moment1, moment2]

total_weight_input = float(input("Enter total weight (pounds): "))

cl = float(input("Enter lift coefficient (Cl): "))
rho = float(input("Enter air density (kg/m^3): "))
v = float(input("Enter velocity (m/s): "))
s = float(input("Enter wing area (m^2): "))
cd = float(input("Enter drag coefficient (Cd): "))
mass = float(input("Enter mass (kg): "))

g_input = input("Enter gravitational acceleration (default 9.81): ")
g = float(g_input) if g_input else 9.81

thrust = float(input("Enter thrust (N): "))
drag = float(input("Enter drag (N): "))
initial_velocity = float(input("Enter initial velocity (m/s): "))
acceleration_input = float(input("Enter acceleration (m/s^2): "))
time = float(input("Enter time (s): "))



def pretty_print(range_, endurance, total_weight, cg_position, lift, drag, weight, acceleration, velocity, distance):
    print("\nPerformance Calculations:")
    print("Range: {} miles".format(range_))
    print("Endurance: {} hours".format(endurance))
    print("Total Weight: {} pounds".format(total_weight))
    print("Center of Gravity Position: {} feet".format(cg_position))
    print("Lift: {} Newtons".format(lift))
    print("Drag: {} Newtons".format(drag))
    print("Weight: {} Newtons".format(weight))
    print("Acceleration: {} m/s^2".format(acceleration))
    print("Velocity: {} m/s".format(velocity))
    print("Distance: {} meters".format(distance))


def calculate_range(fuel_capacity, fuel_consumption_rate, true_air_speed):
    range_hour = fuel_capacity / fuel_consumption_rate
    range_miles = range_hour * true_air_speed
    return range_miles


def calculate_endurance(fuel_capacity, fuel_consumption_rate):
    return fuel_capacity / fuel_consumption_rate


def calculate_total_weight(payload, fuel_weight):
    return payload + fuel_weight


def calculate_cg_position(moment_list, total_weight):
    total_moment = sum(moment_list)
    return total_moment / total_weight


def calculate_lift(cl, rho, v, s):
    return 0.5 * cl * rho * v**2 * s


def calculate_drag(cd, rho, v, s):
    return 0.5 * cd * rho * v**2 * s


def calculate_weight(mass, g):
    return mass * g


def calculate_acceleration(thrust, drag, weight, mass):
    return (thrust - drag - weight) / mass


def calculate_velocity(velocity, acceleration, time):
    return velocity + acceleration * time


def calculate_distance(velocity, time):
    return velocity * time


#Calculation
range_ = calculate_range(fuel_capacity, fuel_consumption_rate, true_air_speed)
endurance = calculate_endurance(fuel_capacity, fuel_consumption_rate)
total_weight = calculate_total_weight(payload, fuel_weight)
cg_position = calculate_cg_position(moment_list, total_weight_input)
lift = calculate_lift(cl, rho, v, s)
drag_force = calculate_drag(cd, rho, v, s)
weight_force = calculate_weight(mass, g)
acceleration = calculate_acceleration(thrust, drag_force, weight_force, mass)
velocity = calculate_velocity(initial_velocity, acceleration_input, time)
distance = calculate_distance(velocity, time)


#Output
pretty_print(range_, endurance, total_weight, cg_position, lift, drag_force, weight_force, acceleration, velocity, distance)


def save_info_to_file(range_, endurance, total_weight, cg_position, lift, drag, weight, acceleration, velocity, distance, file):
    file.write("Performance Calculation:\n")
    file.write("Range: {} miles\n".format(range_))
    file.write("Endurance: {} hours\n".format(endurance))
    file.write("Total Weight: {} pounds\n".format(total_weight))
    file.write("Center of Gravity: {} feet\n".format(cg_position))
    file.write("Lift: {} Newtons\n".format(lift))
    file.write("Drag: {} Newtons\n".format(drag))
    file.write("Weight: {} Newtons\n".format(weight))
    file.write("Acceleration: {} m/s^2\n".format(acceleration))
    file.write("Velocity: {} m/s\n".format(velocity))
    file.write("Distance: {} meters\n".format(distance))


with open("aircraft_performance_analysis.txt", "w") as f:
    save_info_to_file(range_, endurance, total_weight, cg_position, lift, drag_force, weight_force, acceleration, velocity, distance, file=f)

print("\n✅ Data saved to 'aircraft_performance_analysis.txt'")
