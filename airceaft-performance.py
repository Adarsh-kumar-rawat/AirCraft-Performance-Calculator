# Aircraft Performance Calculator

import matplotlib.pyplot as plt

"""
# --- Pre-defined variable values ---
fuel_capacity = 1000  # gallons
fuel_consumption_rate = 50  # gallons per hour
true_air_speed = 150  # knots
payload = 5000  # pounds
fuel_weight = 6000  # pounds
moment_list = [10000, 2500]  # pound-feet
total_weight = 1500  # pounds
cl = 1.5  # lift coefficient
rho = 1.225  # air density in kg/m^3
v = 100  # velocity in m/s
s = 20  # wing area in m^2
cd = 0.02  # drag coefficient
mass = 5000  # mass in kg
g = 9.81  # acceleration due to gravity in m/s^2
thrust = 6000  # thrust in N
drag = 5000  # drag in N
velocity = 50  # initial velocity in m/s
acceleration = 2  # acceleration in m/s^2
time = 10  # time in seconds """

# User Input Section
fuel_capacity = float(input("Enter fuel capacity (gallons) [default 1000]: ") or 1000)
fuel_consumption_rate = float(input("Enter fuel consumption rate (gallons/hour) [default 50]: ") or 50)
true_air_speed = float(input("Enter true air speed (knots) [default 150]: ") or 150)
payload = float(input("Enter payload (pounds) [default 5000]: ") or 5000)
fuel_weight = float(input("Enter fuel weight (pounds) [default 6000]: ") or 6000)

print("\nEnter two moment values (pound-feet):")
moment1 = float(input("Moment 1 [default 10000]: ") or 10000)
moment2 = float(input("Moment 2 [default 2500]: ") or 2500)
moment_list = [moment1, moment2]

total_weight = float(input("Enter total weight (pounds) [default 1500]: ") or 1500)
cl = float(input("Enter lift coefficient (Cl) [default 1.5]: ") or 1.5)
rho = float(input("Enter air density (kg/m^3) [default 1.225]: ") or 1.225)
v = float(input("Enter velocity (m/s) [default 100]: ") or 100)
s = float(input("Enter wing area (m^2) [default 20]: ") or 20)
cd = float(input("Enter drag coefficient (Cd) [default 0.02]: ") or 0.02)
mass = float(input("Enter mass (kg) [default 5000]: ") or 5000)
g_input = input("Enter gravitational acceleration (default 9.81): ")
g = float(g_input) if g_input else 9.81
thrust = float(input("Enter thrust (N) [default 6000]: ") or 6000)
drag = float(input("Enter drag (N) [default 5000]: ") or 5000)
velocity = float(input("Enter initial velocity (m/s) [default 50]: ") or 50)
acceleration = float(input("Enter acceleration (m/s^2) [default 2]: ") or 2)
time = float(input("Enter time (s) [default 10]: ") or 10)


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


# --- Calculations ---
range_ = calculate_range(fuel_capacity, fuel_consumption_rate, true_air_speed)
endurance = calculate_endurance(fuel_capacity, fuel_consumption_rate)
total_weight = calculate_total_weight(payload, fuel_weight)
cg_position = calculate_cg_position(moment_list, total_weight)
lift = calculate_lift(cl, rho, v, s)
drag_force = calculate_drag(cd, rho, v, s)
weight_force = calculate_weight(mass, g)
acceleration_value = calculate_acceleration(thrust, drag_force, weight_force, mass)
velocity_final = calculate_velocity(velocity, acceleration_value, time)
distance = calculate_distance(velocity_final, time)


# --- Output ---
pretty_print(range_, endurance, total_weight, cg_position, lift, drag_force, weight_force, acceleration_value, velocity_final, distance)


# --- Save to File ---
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
    save_info_to_file(range_, endurance, total_weight, cg_position, lift, drag_force, weight_force, acceleration_value, velocity_final, distance, file=f)

print("\n✅ Data saved to 'aircraft_performance_analysis.txt'")


labels = ['Lift', 'Drag', 'Weight']
values = [lift, drag_force, weight_force]

# Bar Chart
plt.figure(figsize=(6, 4))
plt.bar(labels, values, color=['skyblue', 'orange', 'gray'])
plt.title('Aerodynamic Forces Comparison')
plt.xlabel('Forces')
plt.ylabel('Magnitude (Newtons)')
plt.grid(axis='y', linestyle='--', alpha=0.6)

# Pie Chart
plt.figure(figsize=(5,5))
plt.pie([payload, fuel_weight], labels=['Payload', 'Fuel Weight'],
        autopct='%1.1f%%', startangle=140, colors=['lightgreen', 'lightcoral'])
plt.title('Weight Distribution')

# Line Plot
plt.figure(figsize=(6,4))
time_points = list(range(0, int(time)+1))
velocities = [velocity_final + acceleration_value * t for t in time_points]
plt.plot(time_points, velocities, color='dodgerblue', marker='o')
plt.title('Velocity Change Over Time')
plt.xlabel('Time (s)')
plt.ylabel('Velocity (m/s)')
plt.grid(True, linestyle='--', alpha=0.6)

# Show all plots at once
plt.show()
