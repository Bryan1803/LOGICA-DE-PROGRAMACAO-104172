from datetime import datetime
from flask import Flask, render_template

app = Flask(__name__)

# ATUALIZAR A DATA NO RODAPÉ DAS PÁGINAS
@app.context_processor
def atualizar_data():
    return { "anoAtual": datetime.now().year }

# CARREGA A PÁGINA index.html.
@app.route("/")
def index():
    return render_template("index.html")

# CARREGA A PÁGINA sobre.html.
@app.route("/sobre")
def sobre():
    return render_template("sobre.html")

if __name__ == "__main__":
    app.run(debug=True)