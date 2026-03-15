import streamlit as st

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(page_title="Grupo Axioma - Generador", layout="wide")

# --- VARIABLES CORPORATIVAS (Tus datos) ---
COLOR_PRINCIPAL = "#142850"
COLOR_SECUNDARIO = "#7D899B"

# --- ESTILOS VISUALES (Tu marca) ---
st.markdown(f"""
    <style>
    .main {{ background-color: #f0f0f0; }}
    .sidebar .sidebar-content {{ background-color: white; }}
    .firma-nombre {{ font-weight: 700; font-size: 32px; color: {COLOR_PRINCIPAL}; letter-spacing: 1px; }}
    .precio-destacado {{ 
        font-size: 35px; font-weight: 700; color: {COLOR_PRINCIPAL}; 
        padding: 15px 0; border-top: 2px solid #eee; border-bottom: 2px solid #eee; margin: 20px 0;
    }}
    .cuadro-contacto {{ 
        background-color: {COLOR_PRINCIPAL}; color: white; padding: 30px; 
        border-radius: 8px; text-align: center; margin-top: 20px;
    }}
    .etiqueta {{ font-size: 12px; font-weight: 700; color: {COLOR_SECUNDARIO}; letter-spacing: 2px; }}
    </style>
""", unsafe_allow_html=True)

# --- BARRA LATERAL (Donde pegás la info de ZonaProp) ---
with st.sidebar:
    st.image("https://tu-link-al-logo.png", width=200) # Después ponemos el link real de tu logo
    st.header("🛠 Panel de Control")
    st.info("Pegá acá los datos que sacaste de la otra inmobiliaria.")
    
    titulo = st.text_input("Título de la Propiedad", "CASA EN VENTA - 3 DORM.")
    ubicacion = st.text_input("Ubicación", "Cerro de las Rosas, Córdoba")
    precio = st.text_input("Precio (Solo números)", "150000")
    descripcion = st.text_area("Descripción de la propiedad", height=250)
    fotos_raw = st.text_area("Links de fotos (pegá las URLs una debajo de otra)")

# --- VISTA PREVIA (Lo que verá el cliente) ---
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown(f"<div class='firma-nombre'>GRUPO AXIOMA</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='etiqueta'>ARQUITECTURA - INMOBILIARIA - DESARROLLO</div>", unsafe_allow_html=True)
    
    st.title(titulo.upper())
    st.subheader(f"📍 {ubicacion.upper()}")
    
    precio_fmt = f"USD {int(precio):,.0f}".replace(",", ".") if precio.isdigit() else precio
    st.markdown(f"<div class='precio-destacado'>{precio_fmt}</div>", unsafe_allow_html=True)
    
    st.markdown("<div class='etiqueta'>DESCRIPCIÓN Y DETALLES</div>", unsafe_allow_html=True)
    st.write(descripcion)
    
    st.markdown("<div class='etiqueta'>REGISTRO FOTOGRÁFICO</div>", unsafe_allow_html=True)
    if fotos_raw:
        urls = fotos_raw.split('\n')
        for url in urls:
            if url.strip():
                st.image(url.strip(), use_container_width=True)

with col2:
    st.markdown(f"""
        <div class='cuadro-contacto'>
            <h3 style='color: white;'>CONTACTO</h3>
            <p style='color: white;'>inmogrupoaxioma@gmail.com</p>
            <p style='color: white;'>(351) 6138718 / (351) 3646372</p>
            <div style='height:1px; background:white; margin:20px 0;'></div>
            <p style='color: white;'><strong>INSTAGRAM:</strong> @axioma_grupo</p>
            <br>
            <a href='https://wa.me/5493516138718' style='background: #25d366; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; font-weight: bold;'>
                Consultar por WhatsApp
            </a>
        </div>
    """, unsafe_allow_html=True)