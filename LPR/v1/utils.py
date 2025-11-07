import requests

def send_to_api(api_url, plate, lat, lon, timestamp):
    data = {
        "license_plate": plate,
        "latitude": lat,
        "longitude": lon,
        "timestamp": timestamp
    }
    try:
        r = requests.post(api_url, json=data)
        r.raise_for_status()
    except Exception as e:
        print(f"Помилка при надсиланні до API: {e}")
