"""
Kevin
IS 303 - A02

Shipping Calculator
This program calculates shipping cost based on package weight and
destination zone.

Inputs:
- Customer name (string)
- Package weight in pounds (float)
- Destination zone: local, regional, or national (string)

Processes:
- Validate weight (must be positive)
- Validate zone (must be local, regional, or national)
- Determine base rate from weight tier (under 2 lbs, 2-10 lbs, over 10 lbs)
- Apply zone multiplier (local = 1.0, regional = 1.5, national = 2.5)
- Calculate total shipping cost

Outputs:
- Print customer name, weight, zone, and total shipping cost
- Print error message if any input is invalid

"""

#Inputs
zone_list = ["local", "regional", "national"]
name = input("Customer name: ")
weight = input("Package weight (lbs): ")
zone = input("Destination zone (Local, Regional, National): ")

#Validation
weight_check = weight.replace(".","",1)
weight_float = weight_check.isdigit()
if weight_float == True:
    weight = float(weight)

valid_zone = True
if zone.lower() not in zone_list:
    valid_zone = False

ready_to_proceed = True
if weight_float == False:
    print("Invalid input for weight. Please enter a positive numeric value.")
    ready_to_proceed = False

if valid_zone == False:
    print("Invalid input for zone. Please enter a valid zone (Local, Regional, National).")
    ready_to_proceed = False

#Processes
if ready_to_proceed == True:
    if weight <= 2:
        base_rate = 5
        weight_category = "(Under 2 lbs)"
    elif weight >= 2 and weight <= 10:
        base_rate = 10
        weight_category = "(2-10 lbs)"
    elif weight > 10:
        base_rate = 15
        weight_category = "(Over 10 lbs)"

    if zone.lower() == "local":
        zone_multiplier = 1.0
    elif zone.lower() == "regional":
        zone_multiplier = 1.5
    elif zone.lower() == "national":
        zone_multiplier = 2.5
    #Outputs
    print(f"Shipping Summary for {name}\n"
      f"Weight: {weight} lbs | Zone: {zone}\n"
      f"Base rate {weight_category}: ${base_rate}\n"
      f"Zone multiplier: {zone_multiplier}x\n"
      f"Total shipping cost: ${base_rate * zone_multiplier:.2f}")