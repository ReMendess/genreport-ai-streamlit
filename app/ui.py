import streamlit as st

from app.config import DASA_ACCENT, DASA_BLUE, DASA_BLUE_DARK, DASA_BLUE_LIGHT


def inject_dasa_styles() -> None:
    st.markdown(
        f"""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&display=swap');

            .stApp {{
                background: linear-gradient(180deg, #ffffff 0%, {DASA_BLUE_LIGHT} 100%);
                font-family: 'Source Sans 3', sans-serif;
            }}

            [data-testid="stSidebar"] {{
                background: linear-gradient(180deg, {DASA_BLUE_DARK} 0%, {DASA_BLUE} 100%);
            }}

            [data-testid="stSidebar"] * {{
                color: #ffffff !important;
            }}

            [data-testid="stSidebar"] .stButton > button {{
                background: #ffffff;
                color: {DASA_BLUE} !important;
                border: none;
                font-weight: 600;
                border-radius: 8px;
                width: 100%;
            }}

            [data-testid="stSidebar"] .stButton > button:hover {{
                background: {DASA_BLUE_LIGHT};
                color: {DASA_BLUE_DARK} !important;
            }}

            .dasa-hero {{
                background: linear-gradient(135deg, {DASA_BLUE_DARK} 0%, {DASA_BLUE} 55%, {DASA_ACCENT} 100%);
                border-radius: 16px;
                padding: 2rem 2.5rem;
                color: white;
                margin-bottom: 1.5rem;
                box-shadow: 0 8px 24px rgba(0, 61, 165, 0.18);
            }}

            .dasa-hero h1 {{
                margin: 0;
                font-size: 2rem;
                font-weight: 700;
                letter-spacing: -0.02em;
            }}

            .dasa-hero p {{
                margin: 0.75rem 0 0 0;
                opacity: 0.92;
                font-size: 1.05rem;
                max-width: 720px;
            }}

            .dasa-badge {{
                display: inline-block;
                background: rgba(255,255,255,0.18);
                border: 1px solid rgba(255,255,255,0.35);
                border-radius: 999px;
                padding: 0.25rem 0.85rem;
                font-size: 0.8rem;
                font-weight: 600;
                margin-bottom: 0.75rem;
            }}

            .dasa-card {{
                background: #ffffff;
                border: 1px solid #d9e6f5;
                border-radius: 12px;
                padding: 1rem 1.25rem;
                margin-bottom: 1rem;
                box-shadow: 0 2px 8px rgba(0, 40, 85, 0.06);
            }}

            .dasa-card h3 {{
                color: {DASA_BLUE};
                margin: 0 0 0.35rem 0;
                font-size: 1rem;
            }}

            .dasa-card p {{
                margin: 0;
                color: #4a5f7a;
                font-size: 0.92rem;
            }}

            div[data-testid="stChatMessage"] {{
                background: #ffffff;
                border: 1px solid #e3edf8;
                border-radius: 12px;
                padding: 0.5rem 0.25rem;
            }}

            .stChatInputContainer {{
                border-color: {DASA_BLUE} !important;
            }}

            div[data-testid="stMetricValue"] {{
                color: {DASA_BLUE};
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_hero() -> None:
    st.markdown(
        """
        <div class="dasa-hero">
            <div class="dasa-badge">Dasa · Genética Preventiva</div>
            <h1>AIReport Gen-Experience</h1>
            <p>
                Interpretação inteligente de relatórios genéticos com IA generativa,
                busca semântica e arquitetura RAG — em linguagem clara e acessível.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_info_cards() -> None:
    col1, col2, col3 = st.columns(3)
    cards = [
        ("IA Generativa", "Respostas contextualizadas com base no seu relatório."),
        ("Busca Semântica", "Recupera trechos relevantes do documento automaticamente."),
        ("Prevenção", "Linguagem orientada a prevenção, sem diagnóstico médico."),
    ]
    for col, (title, desc) in zip((col1, col2, col3), cards):
        with col:
            st.markdown(
                f"""
                <div class="dasa-card">
                    <h3>{title}</h3>
                    <p>{desc}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
