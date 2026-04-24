from flask import Flask, render_template, request
from pyrastreio import correios
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    eventos = []
    codigo = ""
    erro = ""

    if request.method == "POST":
        codigo = request.form.get("codigo")

        if not codigo:
            erro = "Digite um código"
        else:
            try:
                resultado = correios.rastrear(codigo)

                if resultado and "eventos" in resultado:
                    eventos = resultado["eventos"]
                else:
                    erro = "Nenhum evento encontrado"

            except Exception as e:
                print(e)
                erro = "Erro ao consultar"

    return render_template("index.html", eventos=eventos, codigo=codigo, erro=erro)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))