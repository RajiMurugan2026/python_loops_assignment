# Name: Sri Rajarajeshwari
# Roll Number: iitp_aimltn_2602436
# Assignment: Python Loops & Automation - File Handling Version

# File to store results
filename = "temperature_report.txt"

with open(filename, "w") as f:  # Open file in write mode

    # ===== Task 1: Find Maximum and Minimum =====
    temperatures = [28, 32, 35, 29, 31, 27, 30]

    highest = temperatures[0]
    lowest = temperatures[0]

    for temp in temperatures:
        if temp > highest:
            highest = temp
        if temp < lowest:
            lowest = temp

    f.write("===== Task 1: Find Maximum and Minimum =====\n")
    f.write(f"Highest Temperature: {highest}°C\n")
    f.write(f"Lowest Temperature: {lowest}°C\n\n")


    # ===== Task 2: Count Hot Days (>30°C) =====
    temperatures = [28, 32, 35, 29, 31, 27, 30]

    hot_days_count = 0
    for temp in temperatures:
        if temp <= 30:
            continue
        hot_days_count += 1

    f.write("===== Task 2: Count Hot Days =====\n")
    f.write(f"Hot Days (>30°C): {hot_days_count}\n\n")


    # ===== Task 3: Alert System (Stop if ≥40°C) =====
    temperatures = [28, 32, 35, 40, 31, 33, 30]

    hot_days_before_alert = 0
    day = 0

    f.write("===== Task 3: Alert System =====\n")
    for temp in temperatures:
        day += 1
        if temp >= 40:
            f.write(f"Hot Days before alert: {hot_days_before_alert}\n")
            f.write(f"Alert! Extreme temperature {temp}°C detected on Day {day}\n")
            break
        if temp > 30:
            hot_days_before_alert += 1

print(f"Results stored in file: {filename}")
