# Name : Bhuvaneshwari Arumugam
# Roll Number : IITP_AIMLTN_2602425
# Assignment : Python Loops & Automation - Subjective Question

print("==== Task 1: Find Maximum and Minimum ====")
temperatures = [28,32,35,29,31,27,30]
max_temp = 0
min_temp = temperatures[0]

for temp in temperatures:
    if(temp > max_temp):
        max_temp = temp
    if(temp < min_temp):
        min_temp = temp
print(f"Highest Temperature: {max_temp}°C")
print(f"Lowest Temperature: {min_temp}°C")

print("\n===== Task 2: Count Hot Days =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
hot_days = 0

for temp in temperatures:
    if(temp <= 30): continue
    hot_days += 1
print(f"Hot Days (>30°C): {hot_days}")


print("\n===== Task 3: Alert System =====")
temperatures = [28, 32, 35, 40, 31, 33, 30]
hot_days = 0
alert_day = 0

for index,temp in enumerate(temperatures):
    if(temp >= 30) & (temp < 40): hot_days += 1
    if(temp >= 40):
        alert_day = index+1
        break

print(f"Hot Days before alert: {hot_days}")
print(f"Alert! Extreme temperature 40°C detected on Day {alert_day}")