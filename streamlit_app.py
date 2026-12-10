import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Support Center Pro",
    page_icon="🎫",
    layout="wide",
)

from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

CSV_PATH = Path("data/tickets.csv")


@st.cache_data
def carregar_tickets(caminho: Path) -> pd.DataFrame:
    if not caminho.exists():
        st.error(f"Arquivo não encontrado: {caminho}")
        return pd.DataFrame(columns=["ID", "Titulo", "Cliente", "Status", "Prioridade", "Responsavel"])
    df = pd.read_csv(caminho)
    df.columns = [col.strip() for col in df.columns]
    return df


df = carregar_tickets(CSV_PATH)

st.markdown(
    """
    <style>
        .stApp {
            background-color: #0f172a;
        }
        .block-container {
            padding-top: 3.5rem;
            padding-bottom: 4.5rem;
        }
        .main-title {
            font-size: clamp(28px, 3vw, 40px);
            font-weight: 700;
            color: #ffffff;
            line-height: 1.25;
            margin: 0 0 0.35rem 0;
        }
        .subtitle {
            color: #94a3b8;
            font-size: 1rem;
            margin: 0 0 1.25rem 0;
        }
        .metric-card {
            background: linear-gradient(135deg, #1e293b, #334155);
            padding: 20px 16px;
            border-radius: 16px;
            text-align: center;
            color: #ffffff;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.25);
            min-height: 120px;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }
        .metric-number {
            font-size: 32px;
            font-weight: 700;
            line-height: 1.15;
            margin-bottom: 6px;
        }
        .metric-text {
            color: #cbd5e1;
            font-size: 0.95rem;
            line-height: 1.25;
            white-space: nowrap;
        }
        .card-box {
            background-color: #161d2f;
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 14px;
            padding: 18px;
            margin-bottom: 16px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

if "tickets_df" not in st.session_state:
    st.session_state.tickets_df = pd.DataFrame(
        [
            {
                "ID": "TCK-101",
                "Título": "Falha ao autenticar no portal",
                "Cliente": "Alpha Soluções",
                "Status": "Aberto",
                "Prioridade": "Alta",
                "Responsável": "Ana Souza",
            },
            {
                "ID": "TCK-102",
                "Título": "Exportação de relatório em PDF lenta",
                "Cliente": "Beta Comércio",
                "Status": "Em andamento",
                "Prioridade": "Média",
                "Responsável": "Carlos Lima",
            },
            {
                "ID": "TCK-103",
                "Título": "Erro de permissão em fila de atendimento",
                "Cliente": "Gama Logística",
                "Status": "Resolvido",
                "Prioridade": "Baixa",
                "Responsável": "Mariana Silva",
            },
            {
                "ID": "TCK-104",
                "Título": "Indisponibilidade de webhook de notificação",
                "Cliente": "Delta Saúde",
                "Status": "Pendente",
                "Prioridade": "Crítica",
                "Responsável": "Rafael Costa",
            },
        ]
    )

with st.sidebar:
    st.markdown("### 🎫 Support Center")
    page = st.radio(
        "Menu",
        [
            "🏠 Dashboard",
            "🎫 Tickets",
            "➕ Novo Ticket",
            "📊 Relatórios",
            "⚙️ Configurações",
        ],
    )

df = st.session_state.tickets_df

if page == "🏠 Dashboard":
    st.markdown('<h1 class="main-title">🎫 Support Center Pro</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Painel de gerenciamento de chamados</p>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    kpis = [
        (c1, "125", "Tickets Abertos"),
        (c2, "48", "Em Andamento"),
        (c3, "356", "Resolvidos"),
        (c4, "97%", "SLA"),
    ]
    for col, valor, rotulo in kpis:
        with col:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-number">{valor}</div>
                    <div class="metric-text">{rotulo}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<br>", unsafe_allow_html=True)

    left_col, right_col = st.columns(2)

    with left_col:
        st.subheader("Tickets por Status")
        status_data = pd.DataFrame(
            {
                "Status": ["Aberto", "Em andamento", "Resolvido", "Pendente"],
                "Quantidade": [125, 48, 356, 28],
            }
        )
        fig_status = px.bar(
            status_data,
            x="Status",
            y="Quantidade",
            color="Status",
            text="Quantidade",
            template="plotly_dark",
        )
        fig_status.update_traces(textposition="outside")
        fig_status.update_layout(
            showlegend=False,
            margin=dict(t=24, b=40, l=16, r=16),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
        )
        st.plotly_chart(fig_status, use_container_width=True)

    with right_col:
        st.subheader("Prioridades")
        prio_data = pd.DataFrame(
            {
                "Prioridade": ["Média", "Baixa", "Alta", "Crítica"],
                "Percentual": [54.1, 26.3, 16.0, 3.55],
            }
        )
        fig_prio = px.pie(
            prio_data,
            names="Prioridade",
            values="Percentual",
            hole=0.42,
            template="plotly_dark",
        )
        fig_prio.update_traces(textinfo="percent+label", textposition="outside")
        fig_prio.update_layout(
            margin=dict(t=24, b=36, l=16, r=16),
            paper_bgcolor="rgba(0,0,0,0)",
        )
        st.plotly_chart(fig_prio, use_container_width=True)

elif page == "🎫 Tickets":
    st.markdown('<h1 class="main-title">🎫 Tickets</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Consulta e acompanhamento de chamados</p>', unsafe_allow_html=True)
    st.dataframe(df, use_container_width=True)

elif page == "➕ Novo Ticket":
    st.markdown('<h1 class="main-title">➕ Novo Ticket</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Abrir um novo chamado de suporte</p>', unsafe_allow_html=True)

    with st.form("novo_ticket_form", clear_on_submit=True):
        titulo = st.text_input("Título do chamado")
        cliente = st.text_input("Cliente")
        prioridade = st.selectbox("Prioridade", ["Baixa", "Média", "Alta", "Crítica"])
        responsavel = st.text_input("Responsável", value="Ana Souza")
        submitted = st.form_submit_button("Criar Ticket")

        if submitted and titulo.strip():
            novo_id = f"TCK-{100 + len(df) + 1}"
            novo_registro = pd.DataFrame(
                [
                    {
                        "ID": novo_id,
                        "Título": titulo.strip(),
                        "Cliente": cliente.strip() or "Cliente Geral",
                        "Status": "Aberto",
                        "Prioridade": prioridade,
                        "Responsável": responsavel.strip() or "Não atribuído",
                    }
                ]
            )
            st.session_state.tickets_df = pd.concat([df, novo_registro], ignore_index=True)
            st.success(f"Chamado {novo_id} criado com sucesso.")

elif page == "📊 Relatórios":
    st.markdown('<h1 class="main-title">📊 Relatórios</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Indicadores operacionais e distribuição de chamados</p>', unsafe_allow_html=True)
    st.dataframe(df.groupby(["Status", "Prioridade"], as_index=False).size(), use_container_width=True)

elif page == "⚙️ Configurações":
    st.markdown('<h1 class="main-title">⚙️ Configurações</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Preferências do painel de suporte</p>', unsafe_allow_html=True)
    st.info("Configurações aplicadas para a sessão atual.")
