from datetime import datetime
from flask import Flask, render_template

# CARREGAR AS FUNCIONALIDADES DO FLASK NA VARIÁVEL app.
app = Flask(__name__)

# ATUALIZAR A DATA NO RODAPÉ DAS PÁGINAS
@app.context_processor
def atualizar_data():
    return { 'anoAtual': datetime.now().year }

# CARREGAR A PÁGINA index.html.
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

@app.route('/servicos')
def servicos():
    return render_template('servicos.html')

@app.route('/produtos')
def produtos():
    return render_template('produtos.html')

# FAZ O APP.PY FUNCIUONAR.
if __name__ == '__main__':
    app.run(debug=True)