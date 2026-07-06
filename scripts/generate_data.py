import pandas as pd
import numpy as np
import os

# Create folders if they do not exist
os.makedirs("data", exist_ok=True)

# Set random seed for reproducibility
np.random.seed(42)

# Define airports with realistic annual capacity bounds to allow dynamic saturation scoring
airports = [
    {"name": "Adolfo Suárez Madrid-Barajas", "code": "MAD", "capacity": 75000000, "base_pax": 4800000, "intl_ratio": 0.68, "cargo_base": 48000000},
    {"name": "Josep Tarradellas Barcelona-El Prat", "code": "BCN", "capacity": 65000000, "base_pax": 4200000, "intl_ratio": 0.72, "cargo_base": 13000000},
    {"name": "Palma de Mallorca", "code": "PMI", "capacity": 40000000, "base_pax": 2800000, "intl_ratio": 0.82, "cargo_base": 800000, "seasonal_profile": "ultra-summer"},
    {"name": "Málaga-Costa del Sol", "code": "AGP", "capacity": 24000000, "base_pax": 1700000, "intl_ratio": 0.81, "cargo_base": 200000, "seasonal_profile": "summer"},
    {"name": "Alicante-Elche Miguel Hernández", "code": "ALC", "capacity": 18000000, "base_pax": 1200000, "intl_ratio": 0.86, "cargo_base": 100000, "seasonal_profile": "summer"},
    {"name": "Gran Canaria", "code": "LPA", "capacity": 16000000, "base_pax": 1150000, "intl_ratio": 0.58, "cargo_base": 1500000, "seasonal_profile": "winter-peak"},
    {"name": "Tenerife Sur", "code": "TFS", "capacity": 15000000, "base_pax": 1000000, "intl_ratio": 0.88, "cargo_base": 800000, "seasonal_profile": "winter-peak"},
    {"name": "Valencia", "code": "VLC", "capacity": 12000000, "base_pax": 800000, "intl_ratio": 0.68, "cargo_base": 1200000},
    {"name": "Ibiza", "code": "IBZ", "capacity": 11000000, "base_pax": 700000, "intl_ratio": 0.78, "cargo_base": 100000, "seasonal_profile": "ultra-summer"},
    {"name": "Sevilla", "code": "SVQ", "capacity": 9000000, "base_pax": 650000, "intl_ratio": 0.48, "cargo_base": 500000, "seasonal_profile": "shoulder-peak"}
]

years = [2023, 2024, 2025]
months = list(range(1, 13))

data = []

for yr in years:
    for mo in months:
        # Determine season name
        if mo in [12, 1, 2]:
            season = "Invierno"
        elif mo in [6, 7, 8, 9]:
            season = "Verano"
        else:
            season = "Primavera/Otoño"
            
        for ap in airports:
            profile = ap.get("seasonal_profile", "standard")
            
            # Monthly distribution factors
            if profile == "ultra-summer":
                factors = {1: 0.18, 2: 0.22, 3: 0.45, 4: 0.85, 5: 1.10, 6: 1.45, 7: 1.70, 8: 1.75, 9: 1.40, 10: 0.90, 11: 0.35, 12: 0.25}
            elif profile == "summer":
                factors = {1: 0.45, 2: 0.50, 3: 0.75, 4: 0.95, 5: 1.15, 6: 1.35, 7: 1.50, 8: 1.55, 9: 1.30, 10: 1.05, 11: 0.60, 12: 0.55}
            elif profile == "winter-peak":
                factors = {1: 1.25, 2: 1.28, 3: 1.20, 4: 1.05, 5: 0.85, 6: 0.80, 7: 0.85, 8: 0.90, 9: 0.95, 10: 1.10, 11: 1.20, 12: 1.26}
            elif profile == "shoulder-peak":
                factors = {1: 0.70, 2: 0.78, 3: 0.95, 4: 1.25, 5: 1.20, 6: 0.85, 7: 0.75, 8: 0.78, 9: 1.05, 10: 1.20, 11: 0.90, 12: 0.85}
            else:
                factors = {1: 0.75, 2: 0.78, 3: 0.90, 4: 1.02, 5: 1.08, 6: 1.18, 7: 1.25, 8: 1.28, 9: 1.15, 10: 1.05, 11: 0.82, 12: 0.88}
                
            factor = factors[mo]
            
            trend = 1.0
            if yr == 2024:
                trend = 1.04
            elif yr == 2025:
                trend = 1.07
                
            noise = np.random.uniform(0.95, 1.05)
            passengers = int(ap["base_pax"] * factor * trend * noise)
            
            pax_per_op_base = np.random.uniform(145, 160)
            if season == "Verano":
                pax_per_op_base += 15
            elif season == "Invierno":
                pax_per_op_base -= 5
                
            passengers_per_operation = round(pax_per_op_base, 1)
            operations = int(passengers / passengers_per_operation)
            
            cargo_noise = np.random.uniform(0.90, 1.10)
            cargo_kg = int(ap["cargo_base"] * (1.1 if season == "Invierno" else 0.9) * trend * cargo_noise)
            
            intl_noise = np.random.uniform(-0.03, 0.03)
            international_ratio = min(0.98, max(0.10, round(ap["intl_ratio"] + intl_noise + (0.04 if season == "Verano" else -0.02), 3)))
            
            bag_ratio_base = 0.85 + (0.35 * international_ratio)
            if season == "Verano":
                bag_ratio_base += 0.08
            elif season == "Invierno" and ap.get("seasonal_profile") == "winter-peak":
                bag_ratio_base += 0.12
                
            baggage_ratio = round(bag_ratio_base + np.random.uniform(-0.04, 0.04), 3)
            baggage_estimated = int(passengers * baggage_ratio)
            
            if ap["code"] in ["LPA", "TFS"]:
                weather_base = np.random.uniform(5, 15)
                if mo in [12, 1, 2] and np.random.random() > 0.8:
                    weather_base += 20
            else:
                if mo in [12, 1, 2]:
                    weather_base = np.random.uniform(40, 75)
                elif mo in [6, 7, 8]:
                    weather_base = np.random.uniform(10, 30)
                else:
                    weather_base = np.random.uniform(20, 50)
            
            weather_disruption_score = round(weather_base, 1)
            
            # Saturation based on actual monthly capacity (annual capacity divided by 12)
            monthly_capacity = ap["capacity"] / 12
            sat_ratio = passengers / monthly_capacity
            saturation_score = min(100.0, max(0.0, round(sat_ratio * 75 + np.random.uniform(-5, 5), 1)))
            
            mishandled_base = 3.2
            mishandled_base += (saturation_score * 0.07)
            mishandled_base += (international_ratio * 4.5)
            mishandled_base += (weather_disruption_score * 0.04)
            if season == "Verano":
                mishandled_base += 1.8
                
            baggage_mishandled_rate = round(mishandled_base + np.random.uniform(-0.8, 0.8), 2)
            baggage_mishandled_estimated = int(baggage_estimated * (baggage_mishandled_rate / 1000))
            
            claim_ratio = np.random.uniform(0.68, 0.78)
            baggage_claims_estimated = int(baggage_mishandled_estimated * claim_ratio)
            
            delivery_base = 16.0
            delivery_base += (saturation_score * 0.18)
            delivery_base += (international_ratio * 8.5)
            delivery_base += (weather_disruption_score * 0.08)
            average_delivery_time_min = round(delivery_base + np.random.uniform(-1.5, 1.5), 1)
            
            risk = (
                saturation_score * 0.35 +
                (baggage_mishandled_rate / 14.0 * 100) * 0.35 +
                weather_disruption_score * 0.15 +
                international_ratio * 15.0
            )
            risk_score = min(100.0, max(0.0, round(risk + np.random.uniform(-3, 3), 1)))
            
            if risk_score < 42.0:
                risk_level = "Bajo"
                recommended_action = "Operativa estándar"
            elif risk_score < 68.0:
                risk_level = "Medio"
                recommended_action = "Refuerzo preventivo en franjas punta"
            else:
                risk_level = "Alto"
                recommended_action = "Abrir cintas adicionales, reforzar handling y activar protocolo de comunicación al pasajero"
                
            data.append({
                "year": yr,
                "month": mo,
                "airport_name": ap["name"],
                "airport_code": ap["code"],
                "passengers": passengers,
                "operations": operations,
                "cargo_kg": cargo_kg,
                "passengers_per_operation": passengers_per_operation,
                "season": season,
                "baggage_ratio": baggage_ratio,
                "baggage_estimated": baggage_estimated,
                "international_ratio": international_ratio,
                "weather_disruption_score": weather_disruption_score,
                "baggage_mishandled_rate": baggage_mishandled_rate,
                "baggage_mishandled_estimated": baggage_mishandled_estimated,
                "baggage_claims_estimated": baggage_claims_estimated,
                "average_delivery_time_min": average_delivery_time_min,
                "saturation_score": saturation_score,
                "risk_score": risk_score,
                "risk_level": risk_level,
                "recommended_action": recommended_action
            })

df = pd.DataFrame(data)
df.to_csv("data/bagflow_dataset.csv", index=False)
print(f"Generated dataset with {len(df)} rows and saved to data/bagflow_dataset.csv")
print("Verification count by airport:")
print(df["airport_code"].value_counts())
