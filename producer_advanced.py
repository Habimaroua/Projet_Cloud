# Producteur Python 2 (météo, finance, erreurs)
import time
import random
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS

# --- CONFIGURATION ---
url = "http://localhost:8086"
token = "tjzPNjpjnLdpIveqJFxInKR2hahgWaoD9NvAhbnJeBgY3eXydkS6-XXou-KBaYSMAHhX-svdVu02I3lUOtMPOA==" # À récupérer dans l'UI InfluxDB
org = "myorg"
bucket = "mybucket"

client = InfluxDBClient(url=url, token=token, org=org)
write_api = client.write_api(write_options=SYNCHRONOUS)

# Variables globales pour lisser les courbes (simulations réalistes)
current_price = 100.0
error_count = 0

def simulate_weather():
    # Simule Paris (fixe) et une ville aléatoire
    cities = ["Paris", "Alger", "NewYork"]
    data = []
    for city in cities:
        temp = round(random.uniform(10, 35), 1)
        wind = random.randint(0, 50)
        data.append((city, temp, wind))
    return data

def simulate_finance():
    global current_price
    # Variation aléatoire (Random Walk)
    change = random.uniform(-2.0, 2.5) 
    current_price = max(0, current_price + change)
    return round(current_price, 2)

def simulate_error():
    global error_count
    # 10% de chance d'avoir une erreur système
    is_error = random.random() < 0.1
    if is_error:
        error_count += 1
    return is_error, error_count

print(" Lancement du Producteur Avancé...")

try:
    while True:
        points_to_send = []

        # 1. Météo
        weather_data = simulate_weather()
        for city, temp, wind in weather_data:
            p = Point("weather_metrics") \
                .tag("city", city) \
                .field("temperature", temp) \
                .field("wind_speed", wind)
            points_to_send.append(p)

        # 2. Finance
        price = simulate_finance()
        p_fin = Point("financial_market") \
            .tag("symbol", "BTC-USD") \
            .field("price", price)
        points_to_send.append(p_fin)

        # 3. Erreurs
        is_err, total_err = simulate_error()
        p_err = Point("system_health") \
            .tag("service", "backend_api") \
            .field("error_status", 1 if is_err else 0) \
            .field("total_errors", total_err)
        points_to_send.append(p_err)

        write_api.write(bucket=bucket, org=org, record=points_to_send)
        print(f" Avancé: BTC=${price}, Erreur={is_err}")
        
        time.sleep(1)

except KeyboardInterrupt:
    print("Arrêt du script.")