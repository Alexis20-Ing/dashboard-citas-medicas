
import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración de la página
st.set_page_config(
    page_title="Dashboard de Gestión de Citas Médicas",
    page_icon="🏥",
    layout="wide"
)

# Cargar datos
df = pd.read_csv("citas_medicas.csv")

# Título
st.title("🏥 Dashboard de Gestión de Citas Médicas")
st.markdown("Análisis de las citas médicas registradas.")

# ============================
# KPIs
# ============================
col1, col2, col3 = st.columns(3)

col1.metric("Total de Citas", len(df))
col2.metric("Especialidades", df["especialidad"].nunique())
col3.metric("Estados", df["estado"].nunique())

st.divider()

# ============================
# Gráficos
# ============================

col1, col2 = st.columns(2)

# Citas por especialidad
with col1:
    st.subheader("Citas por Especialidad")

    especialidades = (
        df["especialidad"]
        .value_counts()
        .reset_index()
    )

    especialidades.columns = ["Especialidad", "Cantidad"]

    fig1 = px.bar(
        especialidades,
        x="Especialidad",
        y="Cantidad",
        color="Cantidad",
        text="Cantidad"
    )

    fig1.update_layout(showlegend=False)

    st.plotly_chart(fig1, use_container_width=True)

# Estado de las citas
with col2:
    st.subheader("Estado de las Citas")

    fig2 = px.pie(
        df,
        names="estado",
        hole=0.4
    )

    st.plotly_chart(fig2, use_container_width=True)

# ============================
# Citas por mes
# ============================

df["fecha"] = pd.to_datetime(df["fecha"])
df["Mes"] = df["fecha"].dt.month

citas_mes = (
    df.groupby("Mes")
      .size()
      .reset_index(name="Cantidad")
)

st.subheader("Citas por Mes")

fig3 = px.line(
    citas_mes,
    x="Mes",
    y="Cantidad",
    markers=True
)

st.plotly_chart(fig3, use_container_width=True)
