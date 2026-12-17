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
# Coloque aqui a data do pedido de namoro, ex: "2026-03-20".
# Enquanto estiver None, o contador de namoro não aparece.
DATA_NAMORO = None

# ============================================================
#  ROLÊS DA ROLETA
# ============================================================
futuros_roles = [
    {"nome": "Piquenique e caminhada no Ibirapuera", "imagem": "role-ibira.jpg"},
    {"nome": "Explorar um restaurante novo em São Paulo", "imagem": "role-restaurante.jpg"},
    {"nome": "Ida ao cinema com namoradeira em São Paulo", "imagem": "role-cinema.jpg"},
    {"nome": "Passeio de domingo na Avenida Paulista", "imagem": "role-paulista.jpg"},
    {"nome": "Noite de boliche ou fliperama", "imagem": "role-jogos.jpg"},
    {"nome": "Passar a tarde a passear na Liberdade e provar várias comidas diferentes", "imagem": "role-liberdade.jpg"},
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
        fotos=listar_fotos(),
        roles=[role['nome'] for role in futuros_roles],
    )


@app.route('/sortear')
def sortear():
    role_escolhido = random.choice(futuros_roles)
    return jsonify({
        'role_sorteado': role_escolhido['nome'],
        'imagem_sorteada': role_escolhido['imagem']
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)
