import json

data = {
    "device_id": "DRAIN_02",
    "weight_g": 350.5,
    "volume_ml": 240.0,
    "battery": 50,
    "timestamp": "2026-12-12T08:30:00Z"
}

json_data = json.dumps(data, indent=4)
received_data = json.loads(json_data)


def validate_data(data):
    errors = []

    # Check device_id
    if "device_id" not in data:
        errors.append("Missing device_id")
    elif not isinstance(data["device_id"], str):
        errors.append("Device ID must be a string")

    # Check weight
    if "weight_g" not in data:
        errors.append("Missing weight_g")
    elif not isinstance(data["weight_g"], (int, float)):
        errors.append("Weight must be a number")
    elif data["weight_g"] < 0:
        errors.append("Weight cannot be negative")

    # Check volume
    if "volume_ml" not in data:
        errors.append("Missing volume_ml")
    elif not isinstance(data["volume_ml"], (int, float)):
        errors.append("Volume must be a number")
    elif data["volume_ml"] < 0:
        errors.append("Volume cannot be negative")

    # Check battery
    if "battery" not in data:
        errors.append("Missing battery")
    elif not isinstance(data["battery"], int):
        errors.append("Battery must be an integer")
    elif not 0 <= data["battery"] <= 100:
        errors.append("Battery must be between 0 and 100")

    return errors


# Call function
errors = validate_data(received_data)

# Print result
if len(errors) == 0:
    print("Data is valid")
else:
    print("Data is invalid:")
    for error in errors:
        print("-", error)

# Calculate Drainage Rate
def calculate_drainage_rate(old_volume, new_volume, time_hours):
    if time_hours <= 0:
        return None
    # Check new vol > old vol
    if new_volume < old_volume:
        return None
    
    rate = (new_volume - old_volume) / time_hours
    return rate



print(calculate_drainage_rate(210, 120, 2))