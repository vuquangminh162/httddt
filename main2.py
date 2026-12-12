
import json

# Simulate ESP32 data
data = {
    "device_id": "DRAIN_02",
    "weight_g": 350.5,
    "volume_ml": 210.0,
    "battery": 92,
    "timestamp": "2026-12-12T08:30:00Z"
}


# 1. Validate data
def validate_data(data):
    errors = []

    if "device_id" not in data:
        errors.append("Missing device_id")
    elif not isinstance(data["device_id"], str):
        errors.append("Device ID must be a string")

    if "weight_g" not in data:
        errors.append("Missing weight_g")
    elif not isinstance(data["weight_g"], (int, float)):
        errors.append("Weight must be a number")
    elif data["weight_g"] < 0:
        errors.append("Weight cannot be negative")

    if "volume_ml" not in data:
        errors.append("Missing volume_ml")
    elif not isinstance(data["volume_ml"], (int, float)):
        errors.append("Volume must be a number")
    elif data["volume_ml"] < 0:
        errors.append("Volume cannot be negative")

    if "battery" not in data:
        errors.append("Missing battery")
    elif not isinstance(data["battery"], int):
        errors.append("Battery must be an integer")
    elif not 0 <= data["battery"] <= 100:
        errors.append("Battery must be between 0 and 100")

    return errors


# 2. Calculate drainage rate
def calculate_drainage_rate(old_volume, new_volume, time_hours):
    if time_hours <= 0:
        return None

    if new_volume < old_volume:
        return None

    return (new_volume - old_volume) / time_hours


# 3. Process sensor data
def process_sensor_data(data, old_volume, time_hours):

    errors = validate_data(data)

    if errors:
        return {
            "status": "error",
            "errors": errors
        }

    rate = calculate_drainage_rate(
        old_volume,
        data["volume_ml"],
        time_hours
    )

    if rate is None:
        return {
            "status": "error",
            "errors": ["Cannot calculate drainage rate"]
        }

    return {
        "status": "success",
        "device_id": data["device_id"],
        "volume_ml": data["volume_ml"],
        "drainage_rate": rate
    }


# 4. Simulate receiving data
json_data = json.dumps(data)
received_data = json.loads(json_data)

result = process_sensor_data(
    received_data,
    old_volume=150,
    time_hours=2
)

print(result)
