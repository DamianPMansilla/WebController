import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración de la página
st.set_page_config(page_title="Dashboard de Inversiones", layout="wide")

st.title("📈 Mi Portafolio de Inversiones")

# 1. Entrada de Datos (Simulada o Manual)
# En una app real, podrías cargar un CSV o conectar una DB
if 'data' not in st.session_state:
    # Datos iniciales de ejemplo
    df_init = pd.DataFrame({
        'Fecha': ['2024-01-01', '2024-01-05', '2024-01-10'],
        'Ticker': ['AAPL', 'BTC', 'TSLA'],
        'Compra': [150.0, 42000.0, 200.0],
        'Venta': [155.0, 45000.0, 190.0],
        'Cantidad': [10, 0.5, 5]
    })
    st.session_state.data = df_init

# 2. Visualización de la Tabla
st.subheader("📋 Registro de Operaciones")
# Editores de tabla interactivos (Streamlit permite editar celdas directamente)
edited_df = st.data_editor(st.session_state.data, num_rows="dynamic", use_container_width=True)
st.session_state.data = edited_df


# 3. Gráfico Variable
st.subheader("📊 Análisis Visual")

col1, col2 = st.columns(2)

with col1:
    eje_y = st.selectbox("Selecciona qué visualizar en el eje Y:", 
                         ['Compra', 'Venta', 'Cantidad'])

with col2:
    tipo_grafico = st.radio("Tipo de gráfico:", ['Líneas', 'Barras'], horizontal=True)

# Lógica del gráfico
if tipo_grafico == 'Líneas':
    fig = px.line(edited_df, x='Fecha', y=eje_y, color='Ticker', markers=True,
                  title=f"Evolución de {eje_y} por Ticker")
else:
    fig = px.bar(edited_df, x='Fecha', y=eje_y, color='Ticker', barmode='group',
                 title=f"Comparativa de {eje_y}")

st.plotly_chart(fig, use_container_width=True)