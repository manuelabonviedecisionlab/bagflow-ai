# Diccionario de Datos — bagflow_dataset.csv

El archivo `bagflow_dataset.csv` contiene 21 columnas estructuradas para el análisis mensual e interanual (2023–2025) del flujo de maletas en los principales aeropuertos de España.

| Columna | Tipo de Datos | Descripción |
| :--- | :--- | :--- |
| `year` | Entero (int) | Año del registro (2023, 2024, 2025). |
| `month` | Entero (int) | Mes del registro (1 a 12). |
| `airport_name` | Cadena (str) | Nombre oficial del aeropuerto gestionado por AENA. |
| `airport_code` | Cadena (str) | Código IATA de tres letras del aeropuerto (ej. MAD, BCN, PMI). |
| `passengers` | Entero (int) | Volumen total de pasajeros mensuales. |
| `operations` | Entero (int) | Número de despegues y aterrizajes (operaciones de vuelo) mensuales. |
| `cargo_kg` | Entero (int) | Volumen de carga aérea transportada en kilogramos. |
| `passengers_per_operation` | Decimal (float) | Promedio de pasajeros por aeronave (indicador de tamaño de avión). |
| `season` | Cadena (str) | Temporada operativa (Invierno, Verano, Primavera/Otoño). |
| `baggage_ratio` | Decimal (float) | Ratio estimado de equipaje facturado por pasajero (ej. 1.2 maletas/pax). |
| `baggage_estimated` | Entero (int) | Cantidad de maletas estimadas procesadas en el SATE. |
| `international_ratio` | Decimal (float) | Proporción de pasajeros procedentes de vuelos internacionales (0.00 a 1.00). |
| `weather_disruption_score` | Decimal (float) | Índice de perturbación climatológica acumulado en el mes (0 a 100). |
| `baggage_mishandled_rate` | Decimal (float) | Tasa de equipaje dañado, demorado o perdido por cada 1000 maletas. |
| `baggage_mishandled_estimated`| Entero (int) | Volumen total estimado de maletas con incidencias de gestión. |
| `baggage_claims_estimated` | Entero (int) | Número estimado de reclamaciones formales interpuestas en el hall. |
| `average_delivery_time_min` | Decimal (float) | Tiempo medio de entrega de equipaje en carrusel (en minutos). |
| `saturation_score` | Decimal (float) | Puntuación de saturación del sistema de equipaje (0 a 100). |
| `risk_score` | Decimal (float) | Índice ponderado de riesgo de incidencia de equipaje (0 a 100). |
| `risk_level` | Cadena (str) | Nivel de riesgo cualitativo determinado por el score (Bajo, Medio, Alto). |
| `recommended_action` | Cadena (str) | Plan operativo recomendado (Operativa estándar, Refuerzo, Protocolo especial). |
