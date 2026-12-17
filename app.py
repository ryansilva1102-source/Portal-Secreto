from flask import Flask, render_template, jsonify
import os
import re
import random

app = Flask(__name__)

# ============================================================
#  DATAS ESPECIAIS (formato: ano, mês, dia)
# ============================================================
DATA_CONHECEMOS = "2025-11-02"
DATA_PRIMEIRO_BEIJO = "2026-02-14"
# Dia do pedido de namoro (se colocar None, a caixinha some)
DATA_NAMORO = "2026-05-24"

# ============================================================
#  TELA DE ENTRADA SECRETA
# ============================================================
PERGUNTA_SECRETA = "Qual foi o dia do nosso primeiro beijo?"
# Respostas aceitas (maiúsculas, espaços e acentos não importam)
RESPOSTAS_ACEITAS = ["14/02", "14/2", "14/02/2026", "14/2/2026", "14/02/26",
                     "14 de fevereiro", "14 de fevereiro de 2026", "1402"]

# ============================================================
#  LEGENDAS DAS FOTOS (nome do arquivo -> legenda)
#  Foto sem legenda aqui aparece sem legenda.
# ============================================================
LEGENDAS = {
    "nossa-foto-1.jpg": "O juiz e a coelhinha 🟨🐰",
    "nossa-foto-2.jpg": "Sorriso de quem tá feliz demais 😁",
    "nossa-foto-3.jpg": "Joinha de aprovação 👍",
    "nossa-foto-4.jpg": "Rolezinho pela cidade ❤️",
    "nossa-foto-5.jpg": "Juntinhos 🥰",
    "nossa-foto-6.jpg": "Lado a lado, como sempre ✊",
    "nossa-foto-7.jpg": "A estrela da festa ✨",
    "nossa-foto-8.jpg": "Minha oradora favorita 🎤",
    "nossa-foto-9.jpg": "O BK, protagonista da nossa história 🍔",
    "nossa-foto-10.jpg": "Flagrada chegando 📸",
    "nossa-foto-11.jpg": "Cara de espanto em dupla 😳",
    "nossa-foto-12.jpg": "Eu dormindo e você rindo de mim 😴😂",
    "nossa-foto-13.jpg": "Beijinho no meu melhor sorriso de Halloween 🎃",
    "nossa-foto-14.jpg": "A gente arrumadinho 💫",
    "nossa-foto-15.jpg": "Thermas de São Pedro 🌊",
}

# ============================================================
#  ROLÊS DA ROLETA
# ============================================================
# Cada rolê pode ter uma "imagem" (arquivo na pasta static) ou só um "emoji".
futuros_roles = [
    {"nome": "Piquenique e caminhada no Ibirapuera", "imagem": "role-ibira.jpg"},
    {"nome": "Explorar um restaurante novo em São Paulo", "imagem": "role-restaurante.jpg"},
    {"nome": "Ida ao cinema com namoradeira em São Paulo", "imagem": "role-cinema.jpg"},
    {"nome": "Passeio de domingo na Avenida Paulista", "imagem": "role-paulista.jpg"},
    {"nome": "Noite de boliche ou fliperama", "imagem": "role-jogos.jpg"},
    {"nome": "Passar a tarde a passear na Liberdade e provar várias comidas diferentes", "imagem": "role-liberdade.jpg"},
    {"nome": "Bate e volta para a praia", "imagem": "role-praia.jpg"},
    {"nome": "Noite de pizza, cobertor e maratona de filmes em casa", "emoji": "🍕🎬"},
    {"nome": "Roda de samba no fim de semana", "emoji": "🥁🎶"},
    {"nome": "Visitar um museu juntos (MASP, Pinacoteca ou Catavento)", "emoji": "🖼️"},
    {"nome": "Cozinhar uma receita nova juntos", "emoji": "👩‍🍳👨‍🍳"},
    {"nome": "Ver o pôr do sol em um mirante de São Paulo", "emoji": "🌅"},
    {"nome": "Café da manhã caprichado numa padaria bonita", "emoji": "🥐☕"},
    {"nome": "Karaokê, valendo cantar mal mesmo", "emoji": "🎤"},
    {"nome": "Dia de parque aquático", "emoji": "🌊"},
    {"nome": "Festa junina ou quermesse", "emoji": "🌽🔥"},
    {"nome": "Sorvete e passeio sem rumo pela cidade", "emoji": "🍦"},
    {"nome": "Viagem de fim de semana para algum lugar novo", "emoji": "🧳✈️"},
]


def listar_fotos():
    """Pega sozinho todas as fotos 'nossa-foto-N' da pasta static, em ordem.
    Para colocar uma foto nova, basta salvar como nossa-foto-7.jpg, nossa-foto-8.jpg..."""
    pasta = os.path.join(app.root_path, "static")
    fotos = [f for f in os.listdir(pasta)
             if re.fullmatch(r"nossa-foto-\d+\.(jpe?g|png|webp)", f, re.IGNORECASE)]
    return sorted(fotos, key=lambda f: int(re.search(r"\d+", f).group()))


@app.route('/')
def home():
    return render_template(
        'index.html',
        data_conhecemos=DATA_CONHECEMOS,
        data_beijo=DATA_PRIMEIRO_BEIJO,
        data_namoro=DATA_NAMORO,
        fotos=[{"arquivo": f, "legenda": LEGENDAS.get(f, "")} for f in listar_fotos()],
        roles=futuros_roles,
        pergunta_secreta=PERGUNTA_SECRETA,
        respostas_aceitas=RESPOSTAS_ACEITAS,
    )


@app.route('/sortear')
def sortear():
    role_escolhido = random.choice(futuros_roles)
    return jsonify({
        'role_sorteado': role_escolhido['nome'],
        'imagem_sorteada': role_escolhido.get('imagem'),
        'emoji_sorteado': role_escolhido.get('emoji'),
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)
