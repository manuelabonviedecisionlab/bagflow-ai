def evaluate_risk_components(saturation_score, weather_score, international_ratio, baggage_mishandled_rate):
    """
    Returns a dictionary of percentage contributions of each risk factor.
    """
    # Normalized components matching the generator logic:
    # risk = saturation_score * 0.35 + (baggage_mishandled_rate / 14.0 * 100) * 0.35 + weather_score * 0.15 + international_ratio * 15.0
    sat_contrib = saturation_score * 0.35
    mishandle_contrib = (baggage_mishandled_rate / 14.0 * 100) * 0.35
    weather_contrib = weather_score * 0.15
    intl_contrib = international_ratio * 15.0
    
    total = sat_contrib + mishandle_contrib + weather_contrib + intl_contrib
    if total == 0:
        return {"Saturación": 0, "Incidencias": 0, "Clima": 0, "Internacional": 0}
        
    return {
        "Saturación": round((sat_contrib / total) * 100, 1),
        "Incidencias": round((mishandle_contrib / total) * 100, 1),
        "Clima": round((weather_contrib / total) * 100, 1),
        "Internacional": round((intl_contrib / total) * 100, 1)
    }

def get_risk_theme(risk_level):
    """
    Returns visual properties (color, icon, alert class) associated with a risk level.
    """
    if risk_level == "Bajo":
        return {
            "color": "#06b6d4",       # Turquoise
            "bg_color": "rgba(6, 182, 212, 0.1)",
            "icon": "🟢",
            "badge_class": "badge-low"
        }
    elif risk_level == "Medio":
        return {
            "color": "#d97706",       # Gold
            "bg_color": "rgba(217, 119, 6, 0.1)",
            "icon": "🟡",
            "badge_class": "badge-medium"
        }
    elif risk_level == "Alto":
        return {
            "color": "#ef4444",       # Coral Red
            "bg_color": "rgba(239, 68, 68, 0.1)",
            "icon": "🔴",
            "badge_class": "badge-high"
        }
    return {
        "color": "#94a3b8",           # Gray fallback
        "bg_color": "rgba(148, 163, 184, 0.1)",
        "icon": "⚪",
        "badge_class": "badge-na"
    }

def simulate_risk(saturation_score, weather_score, international_ratio, baggage_mishandled_rate):
    """
    Runs a mock simulation of risk score based on sliders.
    """
    risk = (
        saturation_score * 0.35 +
        (baggage_mishandled_rate / 14.0 * 100) * 0.35 +
        weather_score * 0.15 +
        international_ratio * 15.0
    )
    risk_score = min(100.0, max(0.0, round(risk, 1)))
    
    if risk_score < 42.0:
        level = "Bajo"
    elif risk_score < 68.0:
        level = "Medio"
    else:
        level = "Alto"
        
    return risk_score, level
