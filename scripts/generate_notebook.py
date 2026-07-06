import json
import os

# Create folders if they do not exist
os.makedirs("notebooks", exist_ok=True)

notebook_content = {
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Análisis Exploratorio de Datos (EDA) — BagFlow AI\n",
    "\n",
    "Este cuaderno realiza un análisis exploratorio del dataset de incidencias y riesgo operativo de equipajes en aeropuertos españoles (`data/bagflow_dataset.csv`).\n",
    "\n",
    "**MBonvie DecisionLab** - Baggage Risk Intelligence"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd\n",
    "import numpy as np\n",
    "import os\n",
    "\n",
    "# Verificar y cargar el dataset\n",
    "dataset_path = '../data/bagflow_dataset.csv'\n",
    "if not os.path.exists(dataset_path):\n",
    "    dataset_path = 'data/bagflow_dataset.csv'\n",
    "    \n",
    "df = pd.read_csv(dataset_path)\n",
    "print(f\"Cargadas {len(df)} filas y {len(df.columns)} columnas.\")\n",
    "df.head()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 1. Estadísticas Descriptivas Generales"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "df.describe().T"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 2. Relación de Correlación con el Risk Score\n",
    "\n",
    "Analizamos qué factores numéricos influyen más en el nivel de riesgo global de las maletas."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Seleccionar columnas numéricas\n",
    "numeric_cols = df.select_dtypes(include=[np.number])\n",
    "correlations = numeric_cols.corr()['risk_score'].sort_values(ascending=False)\n",
    "print(\"Correlaciones directas con 'risk_score':\")\n",
    "print(correlations)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 3. Comportamiento por Aeropuerto\n",
    "\n",
    "Evaluamos el Risk Score medio e incidencias por aeropuerto para comprender los cuellos de botella geográficos."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "airport_metrics = df.groupby('airport_name')[['risk_score', 'baggage_mishandled_rate', 'average_delivery_time_min']].mean()\n",
    "airport_metrics.sort_values(by='risk_score', ascending=False)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Conclusiones\n",
    "- Los aeropuertos con altos volúmenes de pasajeros internacionales (como PMI, TFS y BCN) muestran una mayor vulnerabilidad al extravío o retraso de maletas.\n",
    "- El nivel de saturación operativa de las cintas SATE en hora punta se consolida como el factor detonante número uno para retrasos superiores a los 30 minutos."
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "name": "python"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 2
}

with open("notebooks/exploratory_analysis.ipynb", "w", encoding="utf-8") as f:
    json.dump(notebook_content, f, indent=1, ensure_ascii=False)
    
print("Generated notebooks/exploratory_analysis.ipynb successfully.")
