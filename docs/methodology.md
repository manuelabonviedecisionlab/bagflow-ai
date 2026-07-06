# Metodología de Cálculo de Riesgo de Equipaje

El **Risk Score** es un índice sintético formulado por **MBonvie DecisionLab** para monitorizar y estimar la probabilidad de fallos operativos en la gestión del equipaje (SATE) de los aeropuertos. El modelo combina factores de saturación de infraestructura física, complejidad de conexiones internacionales, adversidad climática y tasas de fallo base.

---

## ⚖️ Fórmula del Risk Score

El índice se calcula de acuerdo a la siguiente ponderación de factores normalizados:

$$\text{Risk Score} = (S \times 0.35) + \left(\frac{R_{mish}}{14.0} \times 100 \times 0.35\right) + (W_{dis} \times 0.15) + (I_{ratio} \times 100 \times 0.15)$$

Donde:
1. **$S$ (Saturation Score - Weight: 35%)**: Representa la saturación física del aeropuerto. Se calcula comparando el tráfico de pasajeros real frente a la capacidad de diseño mensual del aeropuerto.
2. **$R_{mish}$ (Mishandled Baggage Rate - Weight: 35%)**: La tasa estimada de maletas mal gestionadas por cada 1000 maletas. Es escalada a porcentaje tomando como referencia operativa un máximo crítico de 14 maletas perdidas por cada 1000.
3. **$W_{dis}$ (Weather Disruption Score - Weight: 15%)**: Representa el impacto de retrasos y dificultades físicas en rampa causadas por condiciones extremas (lluvias intensas, vientos, nevadas, olas de calor).
4. **$I_{ratio}$ (International Ratio - Weight: 15%)**: Proporción de pasajeros internacionales. Los vuelos internacionales implican conexiones complejas de equipaje facturado de tránsito intercontinental, multiplicando el riesgo operativo de pérdida de conexión de maletas.

---

## 📈 Umbrales y Niveles de Riesgo

Una vez calculado el Risk Score general (de 0% a 100%), se categoriza la operativa en tres niveles:

| Rango de Score | Nivel de Riesgo | Acción Sugerida |
| :--- | :--- | :--- |
| **0% a <42%** | **Bajo** | **Operativa estándar**: Gestión rutinaria con personal habitual de rampa y monitorización pasiva. |
| **42% a <68%** | **Medio** | **Refuerzo preventivo**: Aumento de personal de contingencia en franjas horarias punta y preparación del SATE. |
| **68% a 100%** | **Alto** | **Protocolo especial**: Habilitar carruseles adicionales, asignar supervisores en rampa y habilitar códigos de reclamación digital rápida. |
