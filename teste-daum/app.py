from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    ano = datetime.now().year
    return render_template('index.html', anoAtual=ano)

@app.route('/atividades')
def atividades():
    ano = datetime.now().year
    return render_template('atividades.html', anoAtual=ano)

@app.route('/sobre')
def sobre():
    ano = datetime.now().year
    return render_template('sobre.html', anoAtual=ano)

@app.route('/contato')
def contato():
    ano = datetime.now().year
    return render_template('contato.html', anoAtual=ano)

if __name__ == '__main__':
    app.run(debug=True)