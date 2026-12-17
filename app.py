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
#  MÚSICAS (código da música no Spotify: open.spotify.com/track/CÓDIGO)
# ============================================================
MUSICAS = [
    "7Elw15XWLpOi4qzHyAwa9e",
    "08R6gNhlExF03Sjg00AeSS",  # Água de Chuva no Mar
    "6LHDP5yKHUIQxeml0YKUQy",
    "5IAx5ePf9QztrT7MqdCyDT",
    "7JIuqL4ZqkpfGKQhYlrirs",
    "5XlSsxpTi0usJnQSUwBORk",
]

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
    "nossa-foto-1.jpg": "Dia do primeiro beijo",
    "nossa-foto-2.jpg": "Nosso primeiro encontro",
    "nossa-foto-3.jpg": "Ação de Natal cortando papeizinhos",
    "nossa-foto-4.jpg": "PETISTAS ⭐️",
    "nossa-foto-5.jpg": "Negócio chato na Sanfran...",
    "nossa-foto-6.jpg": "...mas sempre juntos",
    "nossa-foto-7.jpg": "Louca, bêbada, apetitosa",
    "nossa-foto-8.jpg": "Minha secretária",
    "nossa-foto-9.jpg": "Pré-Carnavaxis ao lado do nosso amigo BK",
    "nossa-foto-10.jpg": "Carona até o Jabaquara (praticamente a primeira vez que dirigi pra fora de Diadema)",
    "nossa-foto-11.jpg": "Festa do Zé Antonio e seu incrível suco de coco que demorou MUITO",
    "nossa-foto-12.jpg": "Dia do desastre no JET",
    "nossa-foto-13.jpg": "JPT Halloween",
    "nossa-foto-14.jpg": "Nós dois chiquetosos no aniversário na Marinoca",
    "nossa-foto-15.jpg": "Thermas de muito toboágua e piscina de ondas",
}

# ============================================================
#  ROLÊS DA ROLETA
# ============================================================
# Rolês com "imagem" mostram a foto; os sem imagem mostram um cartãozinho
# com o "texto" do rolê (ou uma frase padrão, se não tiver).
futuros_roles = [
    {"nome": "Piquenique e caminhada no Ibirapuera", "imagem": "role-ibira.jpg"},
    {"nome": "Explorar um restaurante novo em São Paulo", "imagem": "role-restaurante.jpg"},
    {"nome": "Ida ao cinema com namoradeira em São Paulo", "imagem": "role-cinema.jpg"},
    {"nome": "Passeio de domingo na Avenida Paulista", "imagem": "role-paulista.jpg"},
    {"nome": "Noite de boliche ou fliperama", "imagem": "role-jogos.jpg"},
    {"nome": "Passar a tarde a passear na Liberdade e provar várias comidas diferentes", "imagem": "role-liberdade.jpg"},
    {"nome": "Bate e volta para a praia", "imagem": "role-praia.jpg"},
    {"nome": "Noite de pizza, cobertor e maratona de filmes em casa"},
    {"nome": "Roda de samba no fim de semana"},
    {"nome": "Visitar um museu juntos (MASP, Pinacoteca ou Catavento)"},
    {"nome": "Cozinhar uma receita nova juntos"},
    {"nome": "Ver o pôr do sol em um mirante de São Paulo"},
    {"nome": "Café da manhã caprichado numa padaria bonita"},
    {"nome": "Karaokê, valendo cantar mal mesmo"},
    {"nome": "Dia de parque aquático"},
    {"nome": "Festa junina ou quermesse"},
    {"nome": "Sorvete e passeio sem rumo pela cidade"},
    {"nome": "Viagem de fim de semana para algum lugar novo"},
    {"nome": "Noite de motel", "texto": "Essa foto a gente não vai colocar aqui."},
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
        musicas=MUSICAS,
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
