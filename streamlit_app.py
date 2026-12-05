import streamlit as st
import pandas as pd
import plotly.express as px

# =========================
# CONFIGURAÇÃO DA PÁGINA
# =========================

st.set_page_config(
    page_title="Support Center Pro",
    page_icon="🎫",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# CSS CUSTOMIZADO
# =========================

st.markdown("""
<style>

.stApp {
    background-color: #0f172a;
}

.main-title {
    font-size: 42px;
    font-weight: 700;
    color: white;
    margin-bottom: 0;
}

.subtitle {
    color: #94a3b8;
    margin-top: -10px;
}

.metric-card {
    background: linear-gradient(135deg,#1e293b,#334155);
    padding: 25px;
    border-radius: 18px;
    text-align: center;
    color: white;
    box-shadow: 0 4px 20px rgba(0,0,0,.25);
}

.metric-number {
    font-size: 34px;
    font-weight: bold;
}

.metric-text {
    color: #cbd5e1;
}

.block-container {
    padding-top: 2rem;
}

</style>
""", unsafe_allow_html=True)

# =========================
# SIDEBAR
# =========================

with st.sidebar:

    st.image(
        "https://cdn-icons-png.flaticon.com/512/9068/9068675.png",
        width=100
    )

    st.title("Support Center")

    page = st.radio(
        "Menu",
        [
            "🏠 Dashboard",
            "🎫 Tickets",
            "➕ Novo Ticket",
            "📊 Relatórios",
            "⚙️ Configurações"
        ]
    )

# =========================
# DASHBOARD
# =========================

if page == "🏠 Dashboard":

    st.markdown(
        '<p class="main-title">🎫 Support Center Pro</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Painel de gerenciamento de chamados</p>',
        unsafe_allow_html=True
    )

    st.write("")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-number">125</div>
            <div class="metric-text">Tickets Abertos</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-number">48</div>
            <div class="metric-text">Em Andamento</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-number">356</div>
            <div class="metric-text">Resolvidos</div>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-number">97%</div>
            <div class="metric-text">SLA</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    # Dados exemplo

    status_df = pd.DataFrame({
        "Status": [
            "Aberto",
            "Em andamento",
            "Resolvido",
            "Pendente"
        ],
        "Quantidade": [125, 48, 356, 22]
    })

    prioridade_df = pd.DataFrame({
        "Prioridade": [
            "Crítica",
            "Alta",
            "Média",
            "Baixa"
        ],
        "Quantidade": [12, 54, 183, 89]
    })

    col1, col2 = st.columns(2)

    with col1:

        fig1 = px.bar(
            status_df,
            x="Status",
            y="Quantidade",
            color="Status",
            title="Tickets por Status",
            template="plotly_dark"
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )

    with col2:

        fig2 = px.pie(
            prioridade_df,
            names="Prioridade",
            values="Quantidade",
            title="Prioridades",
            template="plotly_dark"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

# =========================
# TICKETS
# =========================

elif page == "🎫 Tickets":

    st.title("🎫 Lista de Tickets")

    tickets = pd.DataFrame({
        "ID":[1001,1002,1003,1004],
        "Cliente":[
            "Empresa A",
            "Empresa B",
            "Empresa C",
            "Empresa D"
        ],
        "Status":[
            "Aberto",
            "Em andamento",
            "Resolvido",
            "Aberto"
        ],
        "Prioridade":[
            "Alta",
            "Média",
            "Baixa",
            "Crítica"
        ]
    })

    filtro = st.text_input("🔍 Pesquisar")

    if filtro:
        tickets = tickets[
            tickets.apply(
                lambda x:
                filtro.lower()
                in str(x).lower(),
                axis=1
            )
        ]

    st.dataframe(
        tickets,
        use_container_width=True
    )

# =========================
# NOVO TICKET
# =========================

elif page == "➕ Novo Ticket":

    st.title("➕ Novo Ticket")

    with st.form("ticket_form"):

        cliente = st.text_input("Cliente")

        assunto = st.text_input("Assunto")

        prioridade = st.selectbox(
            "Prioridade",
            [
                "Baixa",
                "Média",
                "Alta",
                "Crítica"
            ]
        )

        descricao = st.text_area("Descrição")

        enviar = st.form_submit_button(
            "Criar Ticket"
        )

        if enviar:

            st.success(
                "✅ Ticket criado com sucesso!"
            )

# =========================
# RELATÓRIOS
# =========================

elif page == "📊 Relatórios":

    st.title("📊 Relatórios")

    st.info(
        "Área destinada à geração de relatórios."
    )

# =========================
# CONFIGURAÇÕES
# =========================

elif page == "⚙️ Configurações":

    st.title("⚙️ Configurações")

    tema = st.selectbox(
        "Tema",
        ["Escuro", "Claro"]
    )

    notificacoes = st.toggle(
        "Receber notificações"
    )

    st.success("Configurações atualizadas.")
