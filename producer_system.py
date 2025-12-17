# Producteur Python 1 (CPU/RAM, capteurs)
import time
import random
import psutil
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS

# --- CONFIGURATION ---
url = "http://localhost:8086"
token = "tjzPNjpjnLdpIveqJFxInKR2hahgWaoD9NvAhbnJeBgY3eXydkS6-XXou-KBaYSMAHhX-svdVu02I3lUOtMPOA==" # À récupérer dans l'UI InfluxDB
org = "myorg"
bucket = "mybucket"

client = InfluxDBClient(url=url, token=token, org=org)
write_api = client.write_api(write_options=SYNCHRONOUS)

def get_system_metrics():
    # Récupération CPU et RAM réels
    cpu = psutil.cpu_percent(interval=None)
    ram = psutil.virtual_memory().percent
    return cpu, ram

def simulate_iot_sensor():
    # Simulation d'une température qui varie légèrement autour de 25°C
    temp = round(random.uniform(20.0, 30.0), 2)
    humidity = random.randint(30, 60)
    return temp, humidity

print(" Lancement du Producteur Système & IoT...")

try:
    while True:
        # 1. Données Système
        cpu, ram = get_system_metrics()
        point_sys = Point("system_metrics") \
            .tag("host", "server_alpha") \
            .field("cpu_usage", cpu) \
            .field("ram_usage", ram)
        
        # 2. Données IoT
        temp, hum = simulate_iot_sensor()
        point_iot = Point("iot_sensor") \
            .tag("sensor_id", "esp32_01") \
            .tag("location", "datacenter") \
            .field("temperature", temp) \
            .field("humidity", hum)

        # Envoi
        write_api.write(bucket=bucket, org=org, record=[point_sys, point_iot])
        print(f" Envoyé: CPU={cpu}%, RAM={ram}%, Temp={temp}°C")
        
        time.sleep(1) # Pause de 1 seconde

except KeyboardInterrupt:
    print("Arrêt du script.")