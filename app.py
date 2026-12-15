from flask import Flask, abort, jsonify, render_template, request

from generators import GERADORES, ErroDeEntrada, gerar

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html", geradores=GERADORES)


@app.route("/gerador/<slug>")
def pagina_gerador(slug):
    if slug not in GERADORES:
        abort(404)
    return render_template("gerador.html", slug=slug, g=GERADORES[slug])


@app.route("/api/gerar/<slug>")
def api_gerar(slug):
    if slug not in GERADORES:
        return jsonify(erro="Gerador não encontrado."), 404
    try:
        return jsonify(resultados=gerar(slug, request.args))
    except ErroDeEntrada as e:
        return jsonify(erro=str(e)), 400


if __name__ == "__main__":
    app.run(debug=True)
