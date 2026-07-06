import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# Standard Month Names mapping
MONTH_NAMES = {
    1: "Ene", 2: "Feb", 3: "Mar", 4: "Abr", 5: "May", 6: "Jun",
    7: "Jul", 8: "Ago", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dic"
}

# Color palette definition
COLOR_TURQUOISE = "#06b6d4"  # Primary Turquoise
COLOR_GOLD = "#d97706"       # Premium Gold
COLOR_DARK_BLUE = "#0f172a"  # Dark Blue background
COLOR_LIGHT_BLUE = "#3b82f6" # Accent Blue
COLOR_RED = "#ef4444"        # Alert Red

def apply_custom_theme(fig, title_text, height=350):
    """
    Applies a clean, modern design theme to a Plotly figure.
    """
    fig.update_layout(
        title={
            'text': title_text,
            'y': 0.95,
            'x': 0.5,
            'xanchor': 'center',
            'yanchor': 'top',
            'font': {'size': 15, 'color': '#ffffff', 'family': 'Outfit, Inter, sans-serif'}
        },
        height=height,
        paper_bgcolor='rgba(17, 24, 39, 0.6)', # Dark card background
        plot_bgcolor='rgba(0,0,0,0)',
        font={'color': '#f1f5f9', 'family': 'Inter, sans-serif'},
        margin=dict(l=50, r=20, t=55, b=45),
        xaxis=dict(
            gridcolor='rgba(226, 232, 240, 0.08)',
            linecolor='rgba(226, 232, 240, 0.15)',
            title_font={'size': 11},
            tickfont={'size': 9}
        ),
        yaxis=dict(
            gridcolor='rgba(226, 232, 240, 0.08)',
            linecolor='rgba(226, 232, 240, 0.15)',
            title_font={'size': 11},
            tickfont={'size': 9}
        ),
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.22,
            xanchor="center",
            x=0.5,
            font=dict(size=9)
        )
    )
    return fig

def plot_passenger_evolution_by_airport(df):
    """
    1. Evolución mensual de pasajeros por aeropuerto
    """
    grouped = df.groupby(["airport_code", "month"])["passengers"].mean().reset_index()
    grouped["Mes"] = grouped["month"].map(MONTH_NAMES)
    grouped = grouped.sort_values("month")
    
    fig = px.line(
        grouped,
        x="Mes",
        y="passengers",
        color="airport_code",
        markers=True,
        labels={"passengers": "Pasajeros (Promedio)", "airport_code": "Aeropuerto", "Mes": "Mes"},
        color_discrete_sequence=px.colors.qualitative.Safe
    )
    fig.update_traces(line=dict(width=2.5), marker=dict(size=6))
    fig = apply_custom_theme(fig, "Evolución Mensual de Pasajeros por Aeropuerto")
    return fig

def plot_baggage_evolution(df):
    """
    2. Evolución mensual de maletas estimadas
    """
    grouped = df.groupby(["year", "month"])["baggage_estimated"].sum().reset_index()
    grouped["Mes"] = grouped["month"].map(MONTH_NAMES)
    grouped = grouped.sort_values("month")
    
    fig = px.line(
        grouped,
        x="Mes",
        y="baggage_estimated",
        color="year",
        markers=True,
        labels={"baggage_estimated": "Maletas Estimadas (Total)", "year": "Año", "Mes": "Mes"},
        color_discrete_map={2023: "#64748b", 2024: COLOR_TURQUOISE, 2025: COLOR_GOLD}
    )
    fig.update_traces(line=dict(width=3), marker=dict(size=7))
    fig = apply_custom_theme(fig, "Evolución Mensual de Maletas Estimadas")
    return fig

def plot_mishandled_by_airport(df):
    """
    3. Incidencias estimadas por aeropuerto
    """
    grouped = df.groupby("airport_code")["baggage_mishandled_estimated"].sum().reset_index()
    grouped = grouped.sort_values("baggage_mishandled_estimated", ascending=False)
    
    fig = px.bar(
        grouped,
        x="airport_code",
        y="baggage_mishandled_estimated",
        labels={"baggage_mishandled_estimated": "Incidencias Totales", "airport_code": "Aeropuerto"},
        color_discrete_sequence=[COLOR_GOLD]
    )
    fig = apply_custom_theme(fig, "Incidencias Estimadas Totales por Aeropuerto")
    fig.update_layout(showlegend=False)
    return fig

def plot_risk_score_by_airport(df):
    """
    4. Risk Score por aeropuerto (promedio)
    """
    grouped = df.groupby(["airport_name", "airport_code"])["risk_score"].mean().reset_index()
    grouped = grouped.sort_values("risk_score")
    
    fig = px.bar(
        grouped,
        x="risk_score",
        y="airport_code",
        orientation="h",
        color="risk_score",
        labels={"risk_score": "Risk Score Medio", "airport_code": "Aeropuerto"},
        color_continuous_scale=[[0, COLOR_TURQUOISE], [0.5, COLOR_GOLD], [1.0, COLOR_RED]],
        hover_data=["airport_name"]
    )
    fig = apply_custom_theme(fig, "Risk Score Medio por Aeropuerto")
    fig.update_coloraxes(showscale=False)
    fig.update_layout(showlegend=False)
    return fig

def plot_top_5_risk_airports(df):
    """
    5. Ranking top 5 aeropuertos con mayor riesgo (promedio)
    """
    grouped = df.groupby(["airport_name", "airport_code"])["risk_score"].mean().reset_index()
    grouped = grouped.sort_values("risk_score", ascending=False).head(5)
    
    fig = px.bar(
        grouped,
        x="airport_code",
        y="risk_score",
        color="risk_score",
        labels={"risk_score": "Risk Score Medio", "airport_code": "Aeropuerto"},
        color_continuous_scale=[[0, COLOR_GOLD], [1.0, COLOR_RED]]
    )
    fig = apply_custom_theme(fig, "Top 5 Aeropuertos con Mayor Risk Score Medio")
    fig.update_coloraxes(showscale=False)
    fig.update_layout(showlegend=False)
    return fig

def plot_seasonal_comparison(df):
    """
    6. Comparativa entre temporada baja (Invierno), media (Primavera/Otoño) y alta (Verano)
    """
    grouped = df.groupby("season")[["risk_score", "baggage_mishandled_rate", "average_delivery_time_min"]].mean().reset_index()
    
    # Sort seasons logically
    season_order = {"Invierno": 0, "Primavera/Otoño": 1, "Verano": 2}
    grouped["order"] = grouped["season"].map(season_order)
    grouped = grouped.sort_values("order").drop(columns=["order"])
    
    fig = px.bar(
        grouped,
        x="season",
        y="risk_score",
        color="season",
        labels={"risk_score": "Risk Score Promedio", "season": "Temporada"},
        color_discrete_map={"Invierno": COLOR_TURQUOISE, "Primavera/Otoño": COLOR_GOLD, "Verano": COLOR_RED}
    )
    fig = apply_custom_theme(fig, "Comparativa de Riesgo por Temporada")
    fig.update_layout(showlegend=False)
    return fig

def plot_passengers_vs_incidents(df):
    """
    7. Relación entre pasajeros e incidencias estimadas (Scatter plot)
    """
    fig = px.scatter(
        df,
        x="passengers",
        y="baggage_mishandled_estimated",
        color="risk_level",
        size="average_delivery_time_min",
        hover_name="airport_name",
        hover_data=["year", "month", "season"],
        labels={
            "passengers": "Volumen de Pasajeros",
            "baggage_mishandled_estimated": "Incidencias Estimadas",
            "risk_level": "Nivel de Riesgo",
            "average_delivery_time_min": "Tiempo Entrega (min)"
        },
        color_discrete_map={"Bajo": COLOR_TURQUOISE, "Medio": COLOR_GOLD, "Alto": COLOR_RED}
    )
    fig = apply_custom_theme(fig, "Correlación: Pasajeros vs. Incidencias de Equipaje")
    fig.update_traces(marker=dict(line=dict(width=1, color='rgba(255,255,255,0.2)')))
    return fig

def plot_risk_level_distribution(df):
    """
    Donut chart of risk levels (re-used for dashboard metrics)
    """
    grouped = df["risk_level"].value_counts().reset_index()
    grouped.columns = ["Nivel de Riesgo", "Registros"]
    
    fig = px.pie(
        grouped,
        names="Nivel de Riesgo",
        values="Registros",
        hole=0.4,
        color="Nivel de Riesgo",
        color_discrete_map={"Bajo": COLOR_TURQUOISE, "Medio": COLOR_GOLD, "Alto": COLOR_RED}
    )
    fig = apply_custom_theme(fig, "Distribución Histórica por Nivel de Riesgo")
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(showlegend=False)
    return fig
