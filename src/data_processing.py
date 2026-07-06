import pandas as pd

def filter_dataset(df, airport=None, year=None, month=None, season=None, risk_level=None):
    """
    Filters the dataset based on selections. 
    Accepts specific values or lists for multi-select, or "Todos"/"Todas" to ignore filtering.
    """
    filtered_df = df.copy()
    
    if airport and airport != "Todos" and airport != ["Todos"]:
        if isinstance(airport, list):
            filtered_df = filtered_df[filtered_df["airport_name"].isin(airport)]
        else:
            filtered_df = filtered_df[filtered_df["airport_name"] == airport]
            
    if year and year != "Todos" and year != ["Todos"]:
        if isinstance(year, list):
            filtered_df = filtered_df[filtered_df["year"].isin(year)]
        else:
            filtered_df = filtered_df[filtered_df["year"] == int(year)]
            
    if month and month != "Todos" and month != ["Todos"]:
        if isinstance(month, list):
            filtered_df = filtered_df[filtered_df["month"].isin(month)]
        else:
            filtered_df = filtered_df[filtered_df["month"] == int(month)]
            
    if season and season != "Todas" and season != ["Todas"]:
        if isinstance(season, list):
            filtered_df = filtered_df[filtered_df["season"].isin(season)]
        else:
            filtered_df = filtered_df[filtered_df["season"] == season]
            
    if risk_level and risk_level != "Todos" and risk_level != ["Todos"]:
        if isinstance(risk_level, list):
            filtered_df = filtered_df[filtered_df["risk_level"].isin(risk_level)]
        else:
            filtered_df = filtered_df[filtered_df["risk_level"] == risk_level]
            
    return filtered_df

def calculate_kpis(df):
    """
    Calculates operational KPIs based on the provided dataframe.
    """
    if len(df) == 0:
        return {
            "passengers": 0,
            "operations": 0,
            "baggage_estimated": 0,
            "baggage_mishandled_estimated": 0,
            "baggage_claims_estimated": 0,
            "average_delivery_time": 0.0,
            "risk_score": 0.0,
            "risk_level": "N/A"
        }
        
    total_passengers = df["passengers"].sum()
    total_operations = df["operations"].sum()
    total_baggage = df["baggage_estimated"].sum()
    total_mishandled = df["baggage_mishandled_estimated"].sum()
    total_claims = df["baggage_claims_estimated"].sum()
    
    # Weighted average or simple average for delivery time and risk
    # Weighted by baggage_estimated makes sense for delivery time, or passengers for risk
    if total_passengers > 0:
        avg_delivery = (df["average_delivery_time_min"] * df["passengers"]).sum() / total_passengers
        avg_risk = (df["risk_score"] * df["passengers"]).sum() / total_passengers
    else:
        avg_delivery = df["average_delivery_time_min"].mean()
        avg_risk = df["risk_score"].mean()
        
    # Get general risk level label based on average risk score
    if avg_risk < 42.0:
        risk_level = "Bajo"
    elif avg_risk < 68.0:
        risk_level = "Medio"
    else:
        risk_level = "Alto"
        
    return {
        "passengers": total_passengers,
        "operations": total_operations,
        "baggage_estimated": total_baggage,
        "baggage_mishandled_estimated": total_mishandled,
        "baggage_claims_estimated": total_claims,
        "average_delivery_time": round(avg_delivery, 1),
        "risk_score": round(avg_risk, 1),
        "risk_level": risk_level
    }
