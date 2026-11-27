
from flask import Flask, render_template, request, redirect, url_for, session, abort
from dados import USUARIAS, CATEGORIAS, POSTAGENS, COMENTARIOS

app = Flask(__name__)
# Chave usada pelo Flask para guardar a conversa do chatbot na sessão.
# Em um projeto real ela ficaria em uma variável de ambiente.
app.secret_key = "troque-esta-chave"

MENSAGEM_INICIAL = "Olá! Eu sou a assistente do HerHealth. Como posso te ajudar hoje?"
RESPOSTA_PADRAO = (
    "Desculpe, ainda não consigo responder, porque não tenho dados para me basear. "
    "Enquanto isso, você pode ler as postagens do blog e, se estiver sentindo algo, "
    "procure um(a) ginecologista."
)


# ---------- funções de apoio ----------

def buscar_usuaria(id_usuaria):
    return next((u for u in USUARIAS if u["id_usuaria"] == id_usuaria), None)


def buscar_categoria(id_categoria):
    return next((c for c in CATEGORIAS if c["id_categoria"] == id_categoria), None)


def montar_postagem(p):
    """Junta a postagem com a autora, a categoria e a quantidade de comentários."""
    return {
        **p,
        "autora": buscar_usuaria(p["id_usuaria"]),
        "categoria": buscar_categoria(p["id_categoria"]),
        "qtd_comentarios": sum(1 for c in COMENTARIOS if c["id_postagem"] == p["id_postagem"]),
    }


def comentarios_da_postagem(id_postagem):
    """Retorna os comentários principais, cada um com a lista de respostas."""
    todos = [{**c, "autora": buscar_usuaria(c["id_usuaria"])}
             for c in COMENTARIOS if c["id_postagem"] == id_postagem]
    principais = [c for c in todos if c["id_comentario_pai"] is None]
    for c in principais:
        c["respostas"] = [r for r in todos if r["id_comentario_pai"] == c["id_comentario"]]
    return principais


# ---------- páginas ----------

# UC01 Ler postagens e UC02 Buscar por categoria
@app.route("/")
def inicio():
    slug = request.args.get("categoria")
    categoria_atual = next((c for c in CATEGORIAS if c["slug"] == slug), None)

    postagens = POSTAGENS
    if categoria_atual:
        postagens = [p for p in POSTAGENS if p["id_categoria"] == categoria_atual["id_categoria"]]

    # Alguns comentários para a seção "a comunidade diz" da página inicial
    depoimentos = []
    for c in COMENTARIOS:
        if c["id_comentario_pai"] is None and len(depoimentos) < 4:
            post = next(p for p in POSTAGENS if p["id_postagem"] == c["id_postagem"])
            depoimentos.append({**c, "autora": buscar_usuaria(c["id_usuaria"]), "postagem": post})

    return render_template(
        "index.html",
        postagens=[montar_postagem(p) for p in postagens],
        depoimentos=depoimentos,
        categorias=CATEGORIAS,
        categoria_atual=categoria_atual,
    )


# UC01 Ler postagens e comentários
@app.route("/postagem/<int:id_postagem>")
def postagem(id_postagem):
    p = next((p for p in POSTAGENS if p["id_postagem"] == id_postagem), None)
    if p is None:
        abort(404)
    return render_template(
        "postagem.html",
        postagem=montar_postagem(p),
        comentarios=comentarios_da_postagem(id_postagem),
    )


# UC03 Conversar com o chatbot (sem login), UC04 aviso e UC05 orientação (resposta padrão por enquanto)
@app.route("/chatbot", methods=["GET", "POST"])
def chatbot():
    # A conversa fica guardada na sessão do navegador (como uma lista de mensagens).
    if "conversa" not in session:
        session["conversa"] = [{"remetente": "chatbot", "texto": MENSAGEM_INICIAL}]

    if request.method == "POST":
        texto = request.form.get("mensagem", "").strip()
        if texto:
            conversa = session["conversa"]
            conversa.append({"remetente": "usuaria", "texto": texto})
            # Por enquanto o chatbot sempre dá a mesma resposta.
            conversa.append({"remetente": "chatbot", "texto": RESPOSTA_PADRAO})
            session["conversa"] = conversa
        # Redireciona para não reenviar a mensagem ao atualizar a página
        # e usa a âncora #fim para rolar até a última mensagem (sem JavaScript).
        return redirect(url_for("chatbot") + "#fim")

    return render_template("chatbot.html", conversa=session["conversa"])


# UC07 Iniciar nova conversa
@app.route("/chatbot/nova", methods=["POST"])
def nova_conversa():
    session.pop("conversa", None)
    return redirect(url_for("chatbot"))


@app.route("/sobre")
def sobre():
    return render_template("sobre.html")


@app.errorhandler(404)
def nao_encontrada(erro):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
