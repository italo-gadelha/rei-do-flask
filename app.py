from flask import Flask,render_template,request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

@app.route('/boas_vindas', methods=['POST'])
def boas_vindas():
    nome = request.form['nome']
    return render_template('boas_vindas.html', nome=nome)

app.run(debug=True)