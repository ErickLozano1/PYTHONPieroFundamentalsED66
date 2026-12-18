import streamlit

streamlit.title("Especializacion en python for Analytics")
streamlit.sidebar.title("Parametros")
streamlit.write("Elaborado por: Piero Cisneros")

# BARRA LATERAL
st.sidebar.title("⚙️ Parámetros")

st.sidebar.subheader("🧭 Navegación")

menu = st.sidebar.radio(
    "Selecciona una opción:",
    [
        "🏠 Inicio",
        "📊 Dashboard",
        "📁 Analizar archivos",
        "🧮 Calculadora",
        "🐍 Aprender Python",
        "👨‍💻 Acerca de"
    ]
)

st.sidebar.divider()

st.sidebar.success("✅ Plataforma activa")
