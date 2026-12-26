#ui/styles.py

import streamlit as st

def cargar_estilos() -> None:
    """Carga estilos globales básicos para la aplicación."""
    st.markdown(_CSS, unsafe_allow_html=True)


_CSS = """
<style>

:root {
    --color-fondo: #0F1117;
    --color-superficie: #1C2333;
    --color-borde: #2E3A50;
    --color-primario: #4A90D9;
    --color-texto: #F0F4F8;
    --color-secundario: #A0AEC0;
}

html, body, [class*="css"] {
    font-family: Arial, sans-serif;
    color: var(--color-texto);
}

h1, h2, h3 {
    color: var(--color-texto);
}

[data-testid="stSidebar"] {
    background-color: var(--color-superficie);
    border-right: 1px solid var(--color-borde);
}

[data-testid="stTabs"] [data-baseweb="tab-list"] {
    border-bottom: 1px solid var(--color-borde);
}

[data-testid="stTabs"] [data-baseweb="tab"] {
    font-weight: 500;
    color: var(--color-secundario);
}

[data-testid="stTabs"] [aria-selected="true"] {
    color: var(--color-primario) !important;
    border-bottom: 2px solid var(--color-primario) !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid var(--color-borde);
    border-radius: 8px;
    overflow: hidden;
}

[data-testid="stButton"] > button {
    background-color: var(--color-primario);
    color: white;
    border: none;
    border-radius: 8px;
}

hr {
    border-color: var(--color-borde);
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}


.stApp {
    background: radial-gradient(900px 500px at 85% -5%, #3b2a6b66, transparent),
                radial-gradient(700px 500px at 10% 100%, #0f4c7555, transparent), #0F1117;
}
h1 {
    background: linear-gradient(90deg, #6EC6FF, #B794F6, #6EC6FF);
    background-size: 200% auto;
    -webkit-background-clip: text; background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: brillo 8s linear infinite;
}
@keyframes brillo { to { background-position: 200% center; } }
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #1C2333, #232B45);
    border: 1px solid var(--color-borde); border-radius: 14px; padding: 14px;
    transition: transform .2s, border-color .2s, box-shadow .2s;
}
[data-testid="stMetric"]:hover {
    transform: translateY(-3px); border-color: #7C9CF5; box-shadow: 0 10px 24px #4A90D933;
}
[data-testid="stTabs"] [data-baseweb="tab"] { padding: 8px 18px; border-radius: 10px 10px 0 0; transition: background .2s; }
[data-testid="stTabs"] [data-baseweb="tab"]:hover { background: #4A90D922; }
[data-testid="stExpander"] { border-radius: 12px; background: #1C233388; }
@media (prefers-reduced-motion: reduce) { * { animation: none !important; transition: none !important; } }

</style>
"""