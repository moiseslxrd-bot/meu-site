from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash

app = Flask(__name__)

# 🔥 CONFIG BANCO
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///usuarios.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# 🔥 MODELO USUÁRIO
class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    senha = db.Column(db.String(200))

# 🔥 CRIA BANCO AUTOMÁTICO
with app.app_context():
    db.create_all()

# =========================
# 🔥 ROTAS DO SITE
# =========================

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/sobre')
def sobre():
    return render_template('sobre.html')


@app.route('/cursos')
def cursos():
    return render_template('cursos.html')


@app.route('/contato')
def contato():
    return render_template('contato.html')


@app.route('/registro')
def registro():
    return render_template('registro.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/enviar', methods=['POST'])
def enviar():
    nome = request.form.get('nome')
    email = request.form.get('email')
    mensagem = request.form.get('mensagem')

    print("----- NOVA MENSAGEM -----")
    print("Nome:", nome)
    print("Email:", email)
    print("Mensagem:", mensagem)
    print("-------------------------")

    return "Mensagem enviada com sucesso!"


# =========================
# 🔥 CADASTRO DE USUÁRIO
# =========================

@app.route('/cadastrar', methods=['POST'])
def cadastrar():
    nome = request.form.get('nome')
    email = request.form.get('email')
    senha = request.form.get('senha')

    # 🔥 VALIDAÇÃO BÁSICA
    if not nome or not email or not senha:
        return "Preencha todos os campos!"

    # 🔥 VERIFICA SE EMAIL JÁ EXISTE
    usuario_existente = Usuario.query.filter_by(email=email).first()

    if usuario_existente:
        return "Esse email já está cadastrado!"

    # 🔥 CRIPTOGRAFA SENHA
    senha_hash = generate_password_hash(senha)

    # 🔥 SALVA NO BANCO
    novo_usuario = Usuario(
        nome=nome,
        email=email,
        senha=senha_hash
    )

    db.session.add(novo_usuario)
    db.session.commit()

    return redirect(url_for('home'))


# =========================
# 🔥 INICIAR SERVIDOR
# =========================

if __name__ == '__main__':
    app.run()