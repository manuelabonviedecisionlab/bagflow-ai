def get_recommended_action(risk_level):
    """
    Returns the core recommendation based on the risk level.
    """
    if risk_level == "Bajo":
        return "Operativa estándar"
    elif risk_level == "Medio":
        return "Refuerzo preventivo en franjas punta"
    elif risk_level == "Alto":
        return "Abrir cintas adicionales, reforzar handling y activar protocolo de comunicación al pasajero"
    return "Analizar datos adicionales"

def generate_auto_insight(airport_name, airport_code, year, month, season, kpis, filtered_df):
    """
    Generates a natural language operational insight summary based on the active filters.
    """
    month_names = {
        1: "Enero", 2: "Febrero", 3: "Marzo", 4: "Abril", 5: "Mayo", 6: "Junio",
        7: "Julio", 8: "Agosto", 9: "Septiembre", 10: "Octubre", 11: "Noviembre", 12: "Diciembre"
    }
    
    month_str = month_names.get(month, f"Mes {month}") if isinstance(month, int) else "el periodo seleccionado"
    year_str = str(year) if year else "los años seleccionados"
    
    risk_level = kpis["risk_level"]
    risk_score = kpis["risk_score"]
    passengers = kpis["passengers"]
    baggage_estimated = kpis["baggage_estimated"]
    mishandled = kpis["baggage_mishandled_estimated"]
    claims = kpis["baggage_claims_estimated"]
    deliv_time = kpis["average_delivery_time"]
    
    # Analyze main driver if there is data
    if len(filtered_df) > 0:
        avg_sat = filtered_df["saturation_score"].mean()
        avg_weather = filtered_df["weather_disruption_score"].mean()
        avg_intl = filtered_df["international_ratio"].mean() * 100
        avg_rate = filtered_df["baggage_mishandled_rate"].mean()
        
        # Calculate proportional impacts
        sat_impact = avg_sat * 0.35
        rate_impact = (avg_rate / 14.0 * 100) * 0.35
        weather_impact = avg_weather * 0.15
        intl_impact = avg_intl * 0.15
        
        impacts = {
            "Saturación de Capacidad": sat_impact,
            "Tasa de Equipaje Mal Gestionado": rate_impact,
            "Incidencias Climatológicas": weather_impact,
            "Proporción de Vuelos Internacionales": intl_impact
        }
        main_driver = max(impacts, key=impacts.get)
    else:
        main_driver = "Factores operativos generales"

    # Storytelling & Insight text
    story_intro = f"**Análisis de Inteligencia Operativa - BagFlow AI**\n\n"
    
    if risk_level == "Bajo":
        desc = (
            f"El aeropuerto **{airport_name} ({airport_code})** durante **{month_str} de {year_str}** "
            f"registra una operativa estable con un **Riesgo Bajo** ({risk_score}%). "
            f"El volumen de pasajeros estimado es de **{passengers:,}**, generando aproximadamente **{baggage_estimated:,}** maletas. "
            f"La tasa de incidencias se proyecta en niveles mínimos, resultando en un total de **{mishandled}** maletas mal gestionadas estimadas "
            f"y **{claims}** posibles reclamaciones. El tiempo medio de entrega estimado en carrusel es de **{deliv_time} minutos**."
        )
        action_detail = (
            f"**Recomendación:** {get_recommended_action(risk_level)}. No se requieren recursos extraordinarios. "
            f"Se sugiere mantener los turnos estándar y asegurar el cumplimiento de los Acuerdos de Nivel de Servicio (SLA)."
        )
    elif risk_level == "Medio":
        desc = (
            f"Se detecta una situación de **Riesgo Medio** ({risk_score}%) para el aeropuerto **{airport_name} ({airport_code})** "
            f"en **{month_str} de {year_str}** (Temporada de {season}). El tráfico de **{passengers:,}** pasajeros pondrá a prueba la capacidad local, "
            f"estimándose un movimiento de **{baggage_estimated:,}** maletas. El principal factor de riesgo en este periodo es la **{main_driver}**. "
            f"Se proyectan unas **{mishandled}** maletas con demoras o pérdida temporal, lo que generaría en torno a **{claims}** reclamaciones directas. "
            f"El tiempo de entrega de equipaje podría verse tensionado, elevándose a un promedio de **{deliv_time} minutos**."
        )
        action_detail = (
            f"**Recomendación:** {get_recommended_action(risk_level)}. Es crítico activar planes de contingencia para las franjas horarias "
            f"de mayor saturación de vuelos. Se recomienda reforzar el personal de rampa durante los picos de llegadas y realizar auditorías previas de las cintas."
        )
    else: # Alto
        desc = (
            f"⚠️ **ALERTA OPERATIVA:** Se ha determinado un nivel de **Riesgo Alto** ({risk_score}%) en **{airport_name} ({airport_code})** "
            f"para **{month_str} de {year_str}**. La confluencia de un volumen crítico de pasajeros (**{passengers:,}**) y un aumento en la **{main_driver}** "
            f"generará una fuerte saturación del SATE (Sistema Automatizado de Tratamiento de Equipaje). Se estima que **{mishandled}** equipajes podrían "
            f"sufrir incidencias, disparando las reclamaciones oficiales a **{claims}** casos. El tiempo medio de espera en carrusel ascenderá a **{deliv_time} minutos**, "
            f"lo que compromete severamente la experiencia del pasajero."
        )
        action_detail = (
            f"**Recomendación:** {get_recommended_action(risk_level)}. Se debe ordenar la apertura inmediata de carruseles de contingencia, "
            f"solicitar la presencia física de supervisores en rampa y habilitar el canal digital de reclamaciones (código QR) en las pantallas del hall de llegadas "
            f"para mitigar la congestión en las oficinas de Last Baggage."
        )
        
    return f"{story_intro}{desc}\n\n{action_detail}"
