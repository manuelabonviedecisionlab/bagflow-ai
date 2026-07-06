# ✈️ BagFlow AI – Baggage Risk Intelligence

> **“El viaje no termina cuando aterriza el avión. Termina cuando aparece la maleta.”**

**BagFlow AI** es una solución de análisis predictivo de incidencias de equipaje en la red de aeropuertos españoles (AENA), desarrollada por **MBonvie DecisionLab**. La plataforma transforma datos tradicionales de rampa y vuelos en alertas de riesgo, facilitando la toma de decisiones proactiva para reducir tiempos de entrega y reclamaciones de equipaje.

---

## 🛑 El Problema
La recogida de equipaje es el tramo con mayor impacto emocional en el pasajero. Un aumento repentino del volumen de tráfico en temporada alta tensiona el SATE (Sistema Automatizado de Tratamiento de Equipajes) y desborda la capacidad operativa de los proveedores de handling en pista. La falta de anticipación genera:
- Retrasos superiores a 40 minutos en carruseles.
- Extravíos de maletas en vuelos internacionales con escalas.
- Oficinas de *Last Baggage* saturadas de reclamaciones físicas.

## 🛡️ La Solución
BagFlow AI proporciona un cuadro de mando ejecutivo que calcula el **Risk Score** para cada aeropuerto y mes del año, activando protocolos específicos de respuesta (operativa estándar, refuerzos preventivos o activación de cintas de contingencia). Además, incluye un **simulador interactivo de escenarios de crisis** y un **generador automático de insights** en lenguaje natural.

---

## 📂 Estructura del Proyecto

```text
MBonvieDecisionLab/
└── bagflow-ai/
    ├── app.py                      # Interfaz y dashboard principal de Streamlit
    ├── requirements.txt            # Dependencias del proyecto
    ├── README.md                   # Esta documentación
    ├── .gitignore                  # Exclusiones de control de versión
    ├── data/
    │   └── bagflow_dataset.csv     # Dataset histórico y simulado de AENA (360 registros)
    ├── src/
    │   ├── data_loader.py          # Módulo de lectura con caché de Streamlit
    │   ├── data_processing.py      # Módulo de filtros y cálculo de KPIs
    │   ├── risk_model.py           # Algoritmos de riesgo e interactividad
    │   ├── recommendations.py      # Motor de planes de acción
    │   └── visualization.py        # Generador de gráficos de Plotly
    ├── notebooks/
    │   └── exploratory_analysis.ipynb # Cuaderno Jupyter de análisis exploratorio (EDA)
    ├── assets/
    │   └── logo_placeholder.png     # Logo de identidad visual corporativa
    └── docs/
        ├── project_summary.md      # Resumen ejecutivo
        ├── data_dictionary.md      # Diccionario de datos (21 columnas)
        ├── methodology.md          # Fórmulas de cálculo del Risk Score
        └── demo_malaga.md          # Detalle analítico del caso de estudio de Málaga
```

---

## 📈 KPIs Principales Calculados
- **Pasajeros Mensuales**: Tránsito total en el periodo.
- **Operaciones**: Volumen de despegues y aterrizajes.
- **Maletas Estimadas**: Volumen de bultos procesados por el SATE.
- **Incidencias Estimadas**: Cantidad proyectada de equipajes demorados, perdidos o dañados.
- **Reclamaciones Estimadas**: Quejas formales esperadas en mostradores.
- **Tiempo Medio de Entrega**: Tiempo de espera promedio en carrusel.
- **Risk Score**: Índice sintético ponderado (0-100%).
- **Nivel de Riego**: Estado operativo (Bajo, Medio, Alto).

---

## 🏖️ Caso de Estudio: Málaga-Costa del Sol en Temporada Alta
El aeropuerto de Málaga (AGP) se destaca como el caso de uso central. Durante julio y agosto (Temporada Alta de Verano), el modelo detecta un nivel de **Riesgo Alto** (Risk Score del ~90.0%) con una saturación del SATE superior al 95%. La app incluye un módulo visual exclusivo para analizar este escenario y activar el Plan de Contingencia Especial.

---

## ⚙️ Metodología de Cálculo
El **Risk Score** pondera cuatro variables estratégicas:
- **35%**: Saturación de Capacidad Aeroportuaria (Pasajeros vs. Capacidad).
- **35%**: Tasa de Equipaje Mal Gestionado ($R_{mish}$).
- **15%**: Puntuación de Disrupción Meteorológica (Climatología).
- **15%**: Proporción de Pasajeros Internacionales (Complejidad de conexión).

---

## 🛠️ Cómo Ejecutar en Local

1. Acceda a la carpeta del proyecto:
   ```bash
   cd MBonvieDecisionLab/bagflow-ai
   ```

2. Instale las dependencias necesarias:
   ```bash
   pip install -r requirements.txt
   ```

3. Lance la aplicación de Streamlit:
   ```bash
   streamlit run app.py
   ```

---

## 🚀 Despliegue en Streamlit Cloud

Al configurar la aplicación en la consola de Streamlit Cloud:

- **Si el repositorio de GitHub es `MBonvieDecisionLab`**:
  - **Main file path**: `bagflow-ai/app.py`

- **Si el repositorio de GitHub es únicamente la subcarpeta `bagflow-ai`**:
  - **Main file path**: `app.py`

---

## 👥 Autoría y Créditos
Desarrollado por **MBonvie DecisionLab** para el Datathon AENA Airport Data Dashboard.
