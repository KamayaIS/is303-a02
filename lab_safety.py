"""
Kevin Amaya
IS 303 - A02

Lab experiment safety checker
This program checks if the given lab experiments are safe to perform based on temprature, pressure, and chemical types.

Inputs:
- Experiment names
- Temperatures (in Fahrenheit)
- Pressures (in psi)
- Chemical types (string)
- Hazardous chemicals

Processes:
- Validate temperatures (Must be a realistic number)
- Validate pressure (Must be a positive number)
- Check chemical types against a list of known hazardous chemicals
- Determine if temperature and pressure are within safe limits for the given chemicals

Outputs:
- Safety report (safe/warning/danger) for each experiment

"""
# Inputs
chemicals = ["acid", "base", "ethanol", "ammonia"]
chem_type = input("Chemical used (acid, base, ethanol or ammonia): ")
temp = input("Temperature: ")
pres = input("Pressure: ")

#Validation
temp_check = temp.replace(".", "", 1)
temp_int = temp_check.isdigit()
if temp_int == True:
    temp = float(temp)
temp_valid = True
if temp_int == True:
    if temp <= -80 or temp >= 500:
        temp_valid = False

pres_check = pres.replace(".", "", 1)
pres_int = pres_check.isdigit()
if pres_int == True:
    pres = float(pres)
pres_valid = True
if pres_int == True:
    if pres < 0 or pres > 1000:
        pres_valid = False

valid_chem= True
if chem_type.lower() not in chemicals:
    valid_chem = False

ready_to_process = True
if temp_int == False or temp_valid == False:
    print("Invalid input for temperature. Please enter a numeric value between -80 and 300.")
    ready_to_process = False

if pres_int == False or pres_valid == False:
    print("Invalid input for pressure. Please enter a positive numeric value between 0 and 1000.")
    ready_to_process = False

if valid_chem == False:
    print(f"Invalid Chemical Type, please type one from the given list")
    ready_to_process = False

#Processes
if ready_to_process == True:
    if chem_type.lower() == "acid":
        if temp >= 50 and temp <=120:
            temp_status = f"{int(temp)} is ideal, safe to proceed."
        elif temp >= 32 and temp <= 150:
            temp_status = f"WARNING: {int(temp)} is not an ideal temperature. Proceed with caution."
        else:
            temp_status = f"DANGER: {int(temp)} is outside the safe temperature range. Do not proceed."
    elif chem_type.lower() == "base":
        if temp >= 40 and temp <= 110:
             temp_status = f"{int(temp)} is ideal, safe to proceed."
        elif temp >= 20 and temp <= 140:
            temp_status = f"WARNING: {int(temp)} is not an ideal temperature. Proceed with caution."
        else:
            temp_status = f"DANGER: {int(temp)} is outside the safe temperature range. Do not proceed."
    elif chem_type.lower() == "ethanol":
        if temp >= 32 and temp <= 130:
            temp_status = f"{int(temp)} is ideal, safe to proceed."
        elif temp >= 0 and temp <= 160:
            temp_status = f"WARNING: {int(temp)} is not an ideal temperature. Proceed with caution."
        else: 
            temp_status = f"DANGER: {int(temp)} is outside the safe temperature range. Do not proceed."
    elif chem_type.lower() == "ammonia":
        if temp >= 30 and temp <= 100:
            temp_status = f"{int(temp)} is ideal, safe to proceed."
        elif temp >= 10 and temp <= 130:
            temp_status = f"WARNING: {int(temp)} is not an ideal temperature. Proceed with caution."
        else:
            temp_status = f"DANGER: {int(temp)} is outside the safe temperature range. Do not proceed."
    
    if pres >= 0 and pres <= 50:
        pres_status = f"{int(pres)} psi is ideal, safe to proceed."
    elif pres > 50 and pres <= 250:
        pres_status = f"WARNING: {int(pres)} psi is not an ideal pressure. Proceed with caution."
    else:
        pres_status = f"DANGER: {int(pres)} psi is outside the safe pressure range. Do not proceed."

    #outputs
    print(f"Chemical: {chem_type}\n"
          f"Temperature: {temp_status}\n"
          f"Pressure: {pres_status}")


        