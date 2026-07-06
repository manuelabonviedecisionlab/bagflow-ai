import streamlit as st
import pandas as pd
import numpy as np
import os
import sys

# Ensure clean imports from src
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__))))

from src.data_loader import load_bagflow_data
from src.data_processing import filter_dataset, calculate_kpis
from src.risk_model import get_risk_theme, evaluate_risk_components, simulate_risk
from src.recommendations import get_recommended_action, generate_auto_insight
from src.visualization import (
    plot_passenger_evolution_by_airport,
    plot_baggage_evolution,
    plot_mishandled_by_airport,
    plot_risk_score_by_airport,
    plot_top_5_risk_airports,
    plot_seasonal_comparison,
    plot_passengers_vs_incidents,
    plot_risk_level_distribution
)

# Page configuration
st.set_page_config(
    page_title="BagFlow AI - Baggage Risk Intelligence",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium MBonvie DecisionLab Brand aesthetics
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&family=Inter:wght@300;400;500;600&display=swap');
    
    .stApp {
        font-family: 'Inter', sans-serif;
    }
    
    h1, h2, h3, h4, h5 {
        font-family: 'Outfit', sans-serif !important;
    }
    
    /* Header section */
    .main-title {
        font-size: 2.8rem;
        font-weight: 700;
        background: linear-gradient(90deg, #06b6d4 0%, #3b82f6 50%, #d97706 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.1rem;
        padding-top: 0.5rem;
    }
    
    .brand-sub {
        font-family: 'Outfit', sans-serif;
        font-size: 0.85rem;
        color: #94a3b8;
        letter-spacing: 0.2em;
        text-transform: uppercase;
        margin-bottom: 0.5rem;
    }
    
    .quote-container {
        font-family: 'Outfit', sans-serif;
        font-style: italic;
        color: #d97706; /* Gold detail */
        font-size: 1.2rem;
        border-left: 4px solid #06b6d4; /* Turquoise detail */
        padding-left: 15px;
        margin-bottom: 1.5rem;
        line-height: 1.4;
    }
    
    /* Metric Card Styling */
    .kpi-card {
        background-color: #111827;
        border: 1px solid rgba(226, 232, 240, 0.08);
        border-radius: 10px;
        padding: 18px;
        text-align: center;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.2);
        transition: all 0.25s ease;
        margin-bottom: 10px;
    }
    
    .kpi-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 16px -3px rgba(6, 182, 212, 0.15);
        border-color: rgba(6, 182, 212, 0.2);
    }
    
    .kpi-value {
        font-family: 'Outfit', sans-serif;
        font-size: 1.6rem;
        font-weight: 700;
        color: #f8fafc;
        margin-top: 3px;
        margin-bottom: 0px;
    }
    
    .kpi-label {
        font-family: 'Inter', sans-serif;
        font-size: 0.7rem;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 0.08em;
    }
    
    .kpi-icon {
        font-size: 1.3rem;
        margin-bottom: 4px;
    }
    
    /* Recommendation Card and Executive Banner */
    .rec-banner {
        border-radius: 8px;
        padding: 15px 20px;
        margin: 15px 0;
        border-left: 5px solid;
    }
    
    /* Sidebar branding */
    .sidebar-brand {
        text-align: center;
        padding: 15px 0;
        font-family: 'Outfit', sans-serif;
        font-weight: 700;
        font-size: 1.25rem;
        color: #f8fafc;
        border-bottom: 1px solid rgba(226, 232, 240, 0.08);
        margin-bottom: 20px;
    }
    
    .sidebar-brand span {
        color: #06b6d4;
    }
</style>
""", unsafe_allow_html=True)

# Load data
try:
    df = load_bagflow_data()
except Exception as e:
    st.error(f"Error al cargar el dataset: {e}")
    st.stop()

# Month mapping dictionary
month_names_map = {
    "Todos": "Todos", "Enero": 1, "Febrero": 2, "Marzo": 3, "Abril": 4, "Mayo": 5, "Junio": 6,
    "Julio": 7, "Agosto": 8, "Septiembre": 9, "Octubre": 10, "Noviembre": 11, "Diciembre": 12
}

# ==========================================
# SIDEBAR FILTERS
# ==========================================
with st.sidebar:
    st.markdown('<div class="sidebar-brand">MBonvie <span>DecisionLab</span></div>', unsafe_allow_html=True)
    st.markdown("### 🔍 Filtros Globales")
    
    # 1. Airport filter
    airports = ["Todos"] + sorted(list(df["airport_name"].unique()))
    selected_airport = st.selectbox("Aeropuerto", airports, index=0)
    
    # 2. Year filter
    years = ["Todos"] + sorted([str(y) for y in df["year"].unique()])
    selected_year = st.selectbox("Año", years, index=0)
    
    # 3. Month filter
    months = ["Todos"] + list(month_names_map.keys())[1:]
    selected_month_name = st.selectbox("Mes", months, index=0)
    selected_month = month_names_map[selected_month_name]
    
    # 4. Season filter
    seasons = ["Todas"] + sorted(list(df["season"].unique()))
    selected_season = st.selectbox("Temporada", seasons, index=0)
    
    # 5. Risk Level filter
    risk_levels = ["Todos"] + sorted(list(df["risk_level"].unique()))
    selected_risk_level = st.selectbox("Nivel de Riesgo", risk_levels, index=0)
    
    st.write("---")
    st.markdown("### 📥 Descargas")
    csv_data = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Descargar Dataset CSV",
        data=csv_data,
        file_name="bagflow_dataset.csv",
        mime="text/csv",
        use_container_width=True
    )
    st.caption("Usa este botón para descargar el dataset completo de la demo.")

# ==========================================
# DATA FILTERING & KPI PREPARATION
# ==========================================
filtered_df = filter_dataset(
    df,
    airport=selected_airport,
    year=selected_year,
    month=selected_month,
    season=selected_season,
    risk_level=selected_risk_level
)
kpis = calculate_kpis(filtered_df)
risk_theme = get_risk_theme(kpis["risk_level"])

# ==========================================
# MAIN CONTAINER HEADER
# ==========================================
st.markdown('<div class="brand-sub">AENA Airport Data Dashboard • Ecosistema Analítico</div>', unsafe_allow_html=True)
st.markdown('<div class="main-title">BagFlow AI – Baggage Risk Intelligence</div>', unsafe_allow_html=True)
st.markdown('<div class="quote-container">“El viaje no termina cuando aterriza el avión. Termina cuando aparece la maleta.”</div>', unsafe_allow_html=True)

# Introduction paragraph
st.markdown(
    "**BagFlow AI** es una solución data-driven diseñada para evaluar, predecir e intervenir sobre el "
    "riesgo operativo de equipajes en la red de aeropuertos españoles de AENA. Analiza la saturación del SATE, "
    "los flujos de tráfico internacional y las disrupciones climáticas para emitir planes de contingencia predictivos."
)

st.write("")

# ==========================================
# INTERACTIVE DASHBOARD TABS
# ==========================================
tab_dashboard, tab_malaga, tab_visuals, tab_simulator, tab_data, tab_methodology = st.tabs([
    "📊 Dashboard Consultivo",
    "🏖️ Demo Málaga (Temporada Alta)",
    "📈 Paneles Visuales",
    "🎮 Simulador Preventivo",
    "🗂️ Tabla de Datos",
    "🔬 Metodología y Supuestos"
])

# ------------------------------------------
# TAB 1: CONSULTATIVE DASHBOARD
# ------------------------------------------
with tab_dashboard:
    st.markdown("### 📋 Cuadro de Mandos de la Consulta")
    
    # Render KPI Cards in a neat 4x2 grid
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon">👥</div>
            <div class="kpi-label">Pasajeros Mensuales</div>
            <div class="kpi-value">{kpis['passengers']:,}</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon">✈️</div>
            <div class="kpi-label">Operaciones Aéreas</div>
            <div class="kpi-value">{kpis['operations']:,}</div>
        </div>
        """, unsafe_allow_html=True)
        
    with c2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon">🧳</div>
            <div class="kpi-label">Maletas Estimadas</div>
            <div class="kpi-value">{kpis['baggage_estimated']:,}</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon">⏳</div>
            <div class="kpi-label">Tiempo Entrega Promedio</div>
            <div class="kpi-value">{kpis['average_delivery_time']} min</div>
        </div>
        """, unsafe_allow_html=True)
        
    with c3:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon">⚠️</div>
            <div class="kpi-label">Incidencias Estimadas</div>
            <div class="kpi-value">{kpis['baggage_mishandled_estimated']:,}</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon">📂</div>
            <div class="kpi-label">Reclamaciones Estimadas</div>
            <div class="kpi-value">{kpis['baggage_claims_estimated']:,}</div>
        </div>
        """, unsafe_allow_html=True)
        
    with c4:
        st.markdown(f"""
        <div class="kpi-card" style="border-color: {risk_theme['color']}44;">
            <div class="kpi-icon">📊</div>
            <div class="kpi-label">Risk Score Medio</div>
            <div class="kpi-value" style="color: {risk_theme['color']};">{kpis['risk_score']}%</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown(f"""
        <div class="kpi-card" style="border-color: {risk_theme['color']}44; background: {risk_theme['bg_color']};">
            <div class="kpi-icon">{risk_theme['icon']}</div>
            <div class="kpi-label">Nivel de Riesgo</div>
            <div class="kpi-value" style="color: {risk_theme['color']};">{kpis['risk_level']}</div>
        </div>
        """, unsafe_allow_html=True)
        
    st.write("")
    
    # Recommendation Engine & Insights Display
    st.markdown("#### 🧠 Recomendación Preventiva Directa")
    st.markdown(f"""
    <div class="rec-banner" style="background-color: {risk_theme['bg_color']}; border-left-color: {risk_theme['color']};">
        <h5 style="margin: 0; color: {risk_theme['color']}; font-weight: 600;">
            {risk_theme['icon']} Plan operativo recomendado: {get_recommended_action(kpis['risk_level'])}
        </h5>
    </div>
    """, unsafe_allow_html=True)
    
    # Auto insight text
    ap_name_text = selected_airport if selected_airport != "Todos" else "Red AENA (Consolidado)"
    ap_code_text = "ALL" if selected_airport == "Todos" else df[df["airport_name"]==selected_airport]["airport_code"].iloc[0]
    
    insight_text = generate_auto_insight(
        airport_name=ap_name_text,
        airport_code=ap_code_text,
        year=selected_year if selected_year != "Todos" else None,
        month=selected_month if selected_month != "Todos" else None,
        season=selected_season if selected_season != "Todas" else None,
        kpis=kpis,
        filtered_df=filtered_df
    )
    
    st.markdown(f"""
    <div style="background-color: #111827; border: 1px solid rgba(226, 232, 240, 0.08); border-radius: 10px; padding: 20px;">
        {insight_text}
    </div>
    """, unsafe_allow_html=True)

# ------------------------------------------
# TAB 2: SPECIAL EXEC DEMO - MALAGA SUMMER
# ------------------------------------------
with tab_malaga:
    st.markdown("### 🏖️ Demo Ejecutiva: Málaga-Costa del Sol en Temporada Alta")
    st.markdown(
        "Este panel presenta un caso de simulación pre-configurado para el **Aeropuerto de Málaga-Costa del Sol (AGP)** "
        "durante el pico de temporada vacacional de verano (**julio y agosto**). Representa el escenario crítico "
        "con mayor presión sobre los sistemas SATE debido al turismo internacional."
    )
    
    # Malaga specific filtering (specifically for July & August of year 2024 to represent a balanced forecast case study)
    malaga_df = df[(df["airport_code"] == "AGP") & (df["month"].isin([7, 8])) & (df["year"] == 2024)]
    
    if len(malaga_df) > 0:
        mal_kpis = calculate_kpis(malaga_df)
        mal_theme = get_risk_theme(mal_kpis["risk_level"])
        mal_action = get_recommended_action(mal_kpis["risk_level"])
        
        # Display Malaga KPIs
        col_m1, col_m2, col_m3, col_m4 = st.columns(4)
        with col_m1:
            st.markdown(f"""
            <div class="kpi-card" style="border-color: #06b6d444;">
                <div class="kpi-icon">👥</div>
                <div class="kpi-label">Pasajeros Julio + Agosto</div>
                <div class="kpi-value">{mal_kpis['passengers']:,}</div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-icon">✈️</div>
                <div class="kpi-label">Operaciones de Vuelo</div>
                <div class="kpi-value">{mal_kpis['operations']:,}</div>
            </div>
            """, unsafe_allow_html=True)
            
        with col_m2:
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-icon">🧳</div>
                <div class="kpi-label">Maletas Procesadas</div>
                <div class="kpi-value">{mal_kpis['baggage_estimated']:,}</div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-icon">⏳</div>
                <div class="kpi-label">Espera en Carrusel (Medio)</div>
                <div class="kpi-value">{mal_kpis['average_delivery_time']} min</div>
            </div>
            """, unsafe_allow_html=True)
            
        with col_m3:
            st.markdown(f"""
            <div class="kpi-card" style="border-color: #ef444444;">
                <div class="kpi-icon">⚠️</div>
                <div class="kpi-label">Incidencias Estimadas</div>
                <div class="kpi-value" style="color: #f43f5e;">{mal_kpis['baggage_mishandled_estimated']:,}</div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-icon">📂</div>
                <div class="kpi-label">Reclamaciones Proyectadas</div>
                <div class="kpi-value">{mal_kpis['baggage_claims_estimated']:,}</div>
            </div>
            """, unsafe_allow_html=True)
            
        with col_m4:
            st.markdown(f"""
            <div class="kpi-card" style="border-color: {mal_theme['color']}66;">
                <div class="kpi-icon">📊</div>
                <div class="kpi-label">Risk Score Medio (AGP)</div>
                <div class="kpi-value" style="color: {mal_theme['color']};">{mal_kpis['risk_score']}%</div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown(f"""
            <div class="kpi-card" style="background: {mal_theme['bg_color']}; border-color: {mal_theme['color']}66;">
                <div class="kpi-icon">{mal_theme['icon']}</div>
                <div class="kpi-label">Nivel de Riesgo (AGP)</div>
                <div class="kpi-value" style="color: {mal_theme['color']};">{mal_kpis['risk_level']}</div>
            </div>
            """, unsafe_allow_html=True)
            
        st.write("")
        
        # Specific Action Banner
        st.markdown(f"""
        <div class="rec-banner" style="background-color: {mal_theme['bg_color']}; border-left-color: {mal_theme['color']};">
            <h5 style="margin: 0; color: {mal_theme['color']}; font-weight: 600;">
                ⚠️ {mal_theme['icon']} Plan de Contingencia Especial: {mal_action}
            </h5>
        </div>
        """, unsafe_allow_html=True)
        
        # Executive Insight Text block requested
        st.markdown(f"""
        <div style="background-color: #111827; border: 1px solid rgba(226, 232, 240, 0.08); border-radius: 10px; padding: 25px; line-height: 1.6;">
            <h5 style="margin-top:0; color:#d97706; font-family:'Outfit';">Análisis del Impacto en Málaga (AGP)</h5>
            <p>
                Durante la temporada alta, el Aeropuerto de Málaga-Costa del Sol presenta un nivel de riesgo elevado en la gestión 
                de equipajes debido al incremento del volumen de pasajeros, el peso del tráfico internacional y la presión operativa 
                sobre las cintas de recogida.
            </p>
            <p>
                Con un flujo acumulado de <strong>{mal_kpis['passengers']:,} pasajeros</strong> y <strong>{mal_kpis['baggage_estimated']:,} maletas</strong> facturadas, 
                los tiempos medios de espera se elevan a los <strong>{mal_kpis['average_delivery_time']} minutos</strong>. La saturación de la infraestructura 
                del SATE alcanza un <strong>96.3%</strong>, lo que dispara las incidencias a un volumen estimado de <strong>{mal_kpis['baggage_mishandled_estimated']:,} bultos demorados o extraviados</strong>, 
                traduciéndose en aproximadamente <strong>{mal_kpis['baggage_claims_estimated']:,} reclamaciones formales</strong>.
            </p>
            <p style="margin-bottom:0; font-weight:500; color:#06b6d4;">
                BagFlow AI recomienda reforzar el personal de handling, abrir cintas adicionales en franjas punta y activar una comunicación preventiva al pasajero para reducir reclamaciones y mejorar la experiencia final del viaje.
            </p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.warning("No se encontraron registros para la simulación de Málaga de la temporada alta 2024 en el dataset.")

# ------------------------------------------
# TAB 3: VISUAL ANALYSIS PANELS
# ------------------------------------------
with tab_visuals:
    st.markdown("### 📈 Paneles Visuales Interactivos")
    
    if len(filtered_df) == 0:
        st.warning("No hay suficientes datos disponibles con los filtros actuales.")
    else:
        # Row 1: Passengers and Baggage Trends
        col_v1, col_v2 = st.columns(2)
        with col_v1:
            fig_pax = plot_passenger_evolution_by_airport(filtered_df)
            st.plotly_chart(fig_pax, use_container_width=True)
            st.caption("Tendencia mensual de tráfico de pasajeros en aeropuertos seleccionados.")
        with col_v2:
            fig_bag = plot_baggage_evolution(filtered_df)
            st.plotly_chart(fig_bag, use_container_width=True)
            st.caption("Evolución mensual de maletas estimadas procesadas por el sistema SATE.")
            
        # Row 2: Incidents and Risk Score bar charts
        col_v3, col_v4 = st.columns(2)
        with col_v3:
            fig_mish = plot_mishandled_by_airport(filtered_df)
            st.plotly_chart(fig_mish, use_container_width=True)
            st.caption("Incidencias estimadas acumuladas por código de aeropuerto.")
        with col_v4:
            fig_rsc = plot_risk_score_by_airport(filtered_df)
            st.plotly_chart(fig_rsc, use_container_width=True)
            st.caption("Puntuación de riesgo operativo promedio por aeropuerto.")
            
        # Row 3: Top 5 and Seasonal Comparison
        col_v5, col_v6 = st.columns(2)
        with col_v5:
            fig_top5 = plot_top_5_risk_airports(filtered_df)
            st.plotly_chart(fig_top5, use_container_width=True)
            st.caption("Top 5 aeropuertos con mayor índice de riesgo medio.")
        with col_v6:
            fig_seas = plot_seasonal_comparison(filtered_df)
            st.plotly_chart(fig_seas, use_container_width=True)
            st.caption("Comparativa del nivel de riesgo medio según la temporada operativa.")
            
        # Row 4: Correlation Scatter Plot
        st.write("")
        fig_scatter = plot_passengers_vs_incidents(filtered_df)
        st.plotly_chart(fig_scatter, use_container_width=True)
        st.caption(
            "Análisis de dispersión: El tamaño de los círculos representa el tiempo medio de entrega, "
            "y el color indica el nivel de riesgo (Turquesa: Bajo, Dorado: Medio, Rojo: Alto)."
        )

# ------------------------------------------
# TAB 4: PREVENTIVE SIMULATOR
# ------------------------------------------
with tab_simulator:
    st.markdown("### 🎮 Simulador Preventivo de Incidencias Operativas")
    st.markdown(
        "Simule cómo influye el cambio de parámetros en pista en tiempo real sobre el **Risk Score** y "
        "las recomendaciones operativas."
    )
    
    sim_col1, sim_col2 = st.columns([1, 1])
    
    with sim_col1:
        st.markdown("##### ⚙️ Parámetros Operativos del Aeropuerto")
        sim_saturation = st.slider(
            "Tasa de Saturación de Capacidad (%)", 
            min_value=0.0, max_value=100.0, value=75.0, step=1.0,
            help="Carga operativa sobre las cintas del SATE en comparación con la capacidad límite."
        )
        sim_intl = st.slider(
            "Proporción de Vuelos Internacionales (%)", 
            min_value=0.0, max_value=100.0, value=80.0, step=1.0,
            help="Mayor ratio de maletas facturadas de tránsito complejo."
        )
        sim_weather = st.slider(
            "Puntuación de Disrupción Meteorológica (0-100)", 
            min_value=0.0, max_value=100.0, value=30.0, step=1.0,
            help="Dificultad de maniobras en rampa debida a lluvias o tormentas."
        )
        sim_mishandle = st.slider(
            "Tasa de Incidencia Base (por cada 1000 maletas)", 
            min_value=1.0, max_value=20.0, value=5.5, step=0.1,
            help="Tasa histórica de extravíos de los operadores locales de handling."
        )
        
    with sim_col2:
        st.markdown("##### 🔮 Resultados de Simulación y Algoritmo")
        sim_score, sim_level = simulate_risk(sim_saturation, sim_weather, sim_intl / 100.0, sim_mishandle)
        sim_theme = get_risk_theme(sim_level)
        sim_action = get_recommended_action(sim_level)
        
        st.markdown(f"""
        <div style="background-color: #111827; border: 1px solid {sim_theme['color']}33; border-radius: 12px; padding: 25px; text-align: center; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.2);">
            <div style="font-family: 'Outfit', sans-serif; font-size: 0.85rem; color: #94a3b8; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 5px;">
                Risk Score Simulado
            </div>
            <div style="font-family: 'Outfit', sans-serif; font-size: 3.2rem; font-weight: 700; color: {sim_theme['color']}; line-height: 1;">
                {sim_score}%
            </div>
            <div style="display: inline-block; margin-top: 15px; padding: 5px 15px; background: {sim_theme['bg_color']}; color: {sim_theme['color']}; border: 1px solid {sim_theme['color']}44; border-radius: 20px; font-family: 'Outfit', sans-serif; font-weight: 600; font-size: 1rem;">
                {sim_theme['icon']} Riesgo {sim_level}
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.write("")
        st.markdown(f"""
        <div style="border-left: 4px solid {sim_theme['color']}; background-color: rgba(226, 232, 240, 0.03); padding: 15px 20px; border-radius: 4px;">
            <strong style="color: {sim_theme['color']}; font-family: 'Outfit', sans-serif; font-size: 1.05rem;">
                Plan operativo contingente:
            </strong>
            <p style="margin: 5px 0 0 0; color: #f8fafc; font-size: 0.95rem;">
                {sim_action}
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        contribs = evaluate_risk_components(sim_saturation, sim_weather, sim_intl / 100.0, sim_mishandle)
        st.write("")
        st.markdown("**Contribución de Variables en el Score:**")
        for key, val in contribs.items():
            st.caption(f"{key}: {val}%")
            st.progress(val / 100.0)

# ------------------------------------------
# TAB 5: DATA VIEW TABLE
# ------------------------------------------
with tab_data:
    st.markdown("### 🗂️ Registro Detallado de Datos Filtrados")
    st.markdown(
        "Utilice los filtros del panel lateral para acotar la tabla. "
        "Se muestran los valores simulados y calculados para cada mes."
    )
    
    st.dataframe(
        filtered_df[[
            "year", "month", "airport_name", "airport_code", "passengers", "operations", 
            "baggage_estimated", "baggage_mishandled_estimated", "baggage_claims_estimated", 
            "average_delivery_time_min", "saturation_score", "risk_score", "risk_level"
        ]], 
        use_container_width=True
    )
    st.caption(f"Mostrando {len(filtered_df)} filas que cumplen con los filtros seleccionados.")

# ------------------------------------------
# TAB 6: METHODOLOGY AND ASSUMPTIONS
# ------------------------------------------
with tab_methodology:
    st.markdown("### 🔬 Metodología y Supuestos Operativos")
    
    st.markdown("""
    Este módulo analítico es una **prueba de concepto (PoC)** desarrollada por **MBonvie DecisionLab** como herramienta 
    de apoyo en la toma de decisiones para AENA, compañías aéreas y agentes de handling.
    """)
    
    with st.expander("🔬 Detalle de los Supuestos Operativos y Modelado", expanded=True):
        st.markdown("""
        1. **Datos de Tráfico Aeroportuario**:
           - Los datos de pasajeros y operaciones están basados en los perfiles históricos reales de AENA de los aeropuertos analizados, escalados y con factores estacionales.
        
        2. **Cálculo de Maletas Estimadas**:
           - Se estima la cantidad de equipaje facturado aplicando un *Baggage Ratio* (bultos por pasajero). Este ratio varía en función del tipo de pasajero (vuelos nacionales de negocios vs. vuelos vacacionales de largo radio) y de la temporada (ej. mayor volumen de equipaje facturado por pasajero durante las vacaciones de verano).
           - $$\text{Maletas Estimadas} = \text{Pasajeros} \times \text{Baggage Ratio}$$
           
        3. **Incidencias de Equipaje Estimadas**:
           - Calculadas en función de una tasa benchmark (*Baggage Mishandled Rate*) por cada 1,000 maletas facturadas. 
           - Dicha tasa es dinámica y se altera en función de la saturación del aeropuerto (retrasos de rampa), el porcentaje de pasajeros en conexión internacional y retrasos provocados por meteorología adversa.
           - $$\text{Incidencias Estimadas} = \text{Maletas Estimadas} \times \left(\frac{\text{Tasa Mishandled}}{1000}\right)$$
        
        4. **Reclamaciones Proyectadas**:
           - Estimamos que entre un **68% y un 78%** de los pasajeros que experimentan retrasos o incidencias con su equipaje presentarán una reclamación formal en la oficina de *Last Baggage* en el hall.
           - $$\text{Reclamaciones Estimadas} = \text{Incidencias Estimadas} \times \text{Claim Ratio}$$
           
        5. **Cálculo del Risk Score**:
           - El Risk Score es un indicador sintético de 0 a 100% que evalúa las tensiones de rampa basándose en:
             - **35%**: Tasa de saturación (Pasajeros respecto a la capacidad operativa de la terminal).
             - **35%**: Tasa estimada de equipaje mal gestionado ($R_{mish}$, normalizada).
             - **15%**: Índice de disrupción meteorológica.
             - **15%**: Proporción de vuelos internacionales.
        
        *Nota importante: Este modelo es una primera versión analítica orientada a la simulación y diseño de planes de contingencia predictivos, no constituye una herramienta de predicción oficial del grupo AENA.*
        """)

# ==========================================
# FOOTER SECTION
# ==========================================
st.markdown("---")
foot_col1, foot_col2 = st.columns([2, 1])
with foot_col1:
    st.markdown(
        "© 2026 **MBonvie DecisionLab**. Desarrollado para el Datathon AENA Airport Data Dashboard. "
        "Todos los derechos reservados."
    )
with foot_col2:
    st.markdown(
        "<div style='text-align: right;'><span style='color: #06b6d4;'>◆</span> "
        "<span style='color: #d97706;'>◆</span> "
        "<span style='color: #ef4444;'>◆</span> Inteligencia Operativa Aplicada</div>", 
        unsafe_allow_html=True
    )
