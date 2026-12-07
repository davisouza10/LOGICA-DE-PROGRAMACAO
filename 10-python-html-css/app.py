# INSTALAR UM PROGRAMA.
# pip install flask

from flask import Flask, render_template

# CRIA UMA VARIAVEL 'app' COM AS FUNCIONALIDADES DO FLASK.
app = Flask(__name__)

# FUNÇÃO PARA CHAMAR O ARQUIVO PRINCIPAL 'index.html'.
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

@app.route('/servicos')
def servicos():
    return render_template('servicos.html')

# FUNÇÃO PARA EXECULTAR O ARQUIVO PYTHON (app.py).
if __name__ == '__main__':
    app.run(debug=True)