import streamlit as st
import random

# Configurações da página
st.set_page_config(page_title="Para Sofia", page_icon="💜", layout="centered")

# --- ESTILIZAÇÃO CSS (Corações e Cards) ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400&family=Playfair+Display:ital@1&display=swap');
    
    /* Fundo e Geral */
    .stApp {
        background-color: #080808;
    }

    /* Animação dos Corações Caindo */
    .heart {
        color: #8A2BE2; /* Roxo vibrante */
        font-size: 20px;
        position: fixed;
        top: -10%;
        user-select: none;
        z-index: 0;
        animation: fall linear infinite;
    }

    @keyframes fall {
        0% { transform: translateY(0vh) translateX(0px); opacity: 1; }
        100% { transform: translateY(110vh) translateX(50px); opacity: 0; }
    }

    /* Estilo dos Mini Cards */
    .card-container {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 15px;
        margin-top: 30px;
    }

    .mini-card {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(138, 43, 226, 0.2);
        padding: 20px;
        border-radius: 12px;
        font-family: 'Playfair Display', serif;
        color: #E0E0E0;
        font-style: italic;
        transition: transform 0.3s ease;
    }

    .mini-card:hover {
        transform: translateY(-5px);
        border-color: #8A2BE2;
    }

    .titulo-sofia {
        text-align: center; 
        color: white; 
        font-family: 'Inter', sans-serif; 
        font-weight: 300;
        letter-spacing: 8px;
        margin-bottom: 0px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- GERADOR DE CORAÇÕES (Oculto no HTML) ---
# Isso cria 15 corações com tempos de queda e posições diferentes
hearts_html = ""
for i in range(15):
    pos = random.randint(0, 95)
    dur = random.randint(5, 15)
    delay = random.randint(0, 10)
    hearts_html += f'<div class="heart" style="left:{pos}%; animation-duration:{dur}s; animation-delay:{delay}s;">❤</div>'

st.markdown(hearts_html, unsafe_allow_html=True)

# --- CONTEÚDO DO SITE ---

st.markdown("<h1 class='titulo-sofia'>SOFIA</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#555;'>Pressione o play antes de ler.</p>", unsafe_allow_html=True)

# Player de Música (A música do Sant que você escolheu)
st.video("https://www.youtube.com/watch?v=cyX-BUNcCqs")

st.write("---")

# Seção de Mini Cards com Poemas
st.markdown("<h3 style='color:white; font-family:Inter; font-weight:300;'>Para você...</h3>", unsafe_allow_html=True)

st.markdown("""
    <div class="card-container">
        <div class="mini-card">
            "Sua presença é como o beat perfeito: chega sem avisar e muda todo o clima."
        </div>
        <div class="mini-card">
            "Sofia, entre tantas rimas e batidas, você é a poesia que eu mais gosto de ler."
        </div>
        <div class="mini-card">
            "O mundo lá fora faz muito barulho, aqui dentro, com você, é só sintonia."
        </div>
        <div class="mini-card">
            "Como diz o Sant: a estrela e o vagabundo. Eu me perco no seu brilho e me encontro no seu mundo."
        </div>
    </div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# Uma mensagem final
if st.button("Um último segredo?"):
    st.balloons()
    st.info("Só queria que você soubesse que cada linha desse código foi escrita pensando em você. — Souza")

# Rodapé minimalista
st.markdown("<div style='text-align:center; margin-top:50px; color:#333;'>2023 | Souza Supply Code</div>", unsafe_allow_html=True)
