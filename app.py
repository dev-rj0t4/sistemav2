from flask import Flask, render_template, request, redirect, url_for, session
from funcionarios import Funcionario
from gerencia import Gerencia
from functools import wraps

app = Flask(__name__)
app.secret_key = "uma_chave_unica_e_secreta" 

# Instância do gerenciador (CRUD)
gerencia = Gerencia()

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "usuario" not in session:
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'usuario' not in session:
            return redirect(url_for('login'))
        if session.get('tipo') != 'admin':
            return "<p>Acesso negado: apenas administradores podem acessar esta página.</p><a href='/'>Voltar</a>"
        return f(*args, **kwargs)
    return decorated_function
        

@app.route("/")
def home():
    if 'usuario' not in session:
        return redirect(url_for('login'))
    session.clear()
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def index():
    funcionarios = gerencia.listarFuncionarios()
    if session.get('tipo') == 'admin':
        return render_template('listar.html',funcionarios=funcionarios)
    
    funcionario = gerencia.buscarFuncionario(session['usuario'])
    return render_template('meus_dados.html',funcionario=funcionario)

#página de login
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        senha = request.form['senha']
        
        funcionario = next((f for f in gerencia.listarFuncionarios() if f.email== email and f.senha == senha),None)
        
        if funcionario:
            session['usuario'] = funcionario.nome
            session['tipo'] = funcionario.tipo
            return redirect(url_for('index'))
        else:
            return "<p>Login inválido</p><a href='/login'>Tentar novamente</a>"
        
    return render_template('login.html')

#página de logout
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


# Cadastrar funcionário
@app.route("/cadastrar", methods=["POST"])
@admin_required
def cadastrar():
    nome = request.form["nome"]
    matricula = request.form["matricula"]
    email = request.form["email"]
    senha = request.form["senha"]

    funcionario = Funcionario(nome, matricula, email, senha)
    gerencia.cadastrarFuncionario(funcionario)

    return redirect(url_for("index"))

# Buscar funcionário
@app.route("/buscar")
@admin_required
def buscar():
    nome = request.args.get("nome")
    funcionario = gerencia.buscarFuncionario(nome)

    if funcionario:
        return f"""
        <h2>Funcionário encontrado:</h2>
        <p><b>Nome:</b> {funcionario.nome}</p>
        <p><b>Matrícula:</b> {funcionario.matricula}</p>
        <p><b>Email:</b> {funcionario.email}</p>
        <a href="/">Voltar</a>
        """
    else:
        return "<p>Funcionário não encontrado</p><a href='/'>Voltar</a>"

# Atualizar funcionário
@app.route("/atualizar", methods=["POST"])
@admin_required
def atualizar():
    nome_antigo = request.form["nome_antigo"]
    novo_nome = request.form["novo_nome"]
    nova_matricula = request.form["nova_matricula"]
    novo_email = request.form["novo_email"]
    nova_senha = request.form["nova_senha"]

    msg = gerencia.atualizarFuncionario(nome_antigo, novo_nome, nova_matricula, novo_email, nova_senha)
    return f"<p>{msg}</p><a href='/'>Voltar</a>"

# Remover funcionário
@app.route("/remover", methods=["POST"])
@admin_required
def remover():
    nome = request.form["nome"]
    msg = gerencia.removerFuncionario(nome)
    return f"<p>{msg}</p><a href='/'>Voltar</a>"

@app.route("/meus_dados")
@login_required
def meus_dados():
    usuario_nome = session["usuario"]
    funcionario = gerencia.buscarFuncionario(usuario_nome)
    
    if funcionario:
        return f"""
        <h2>Seus dados:</h2>
        <p><b>Nome:</b> {funcionario.nome}</p>
        <p><b>Matrícula:</b> {funcionario.matricula}</p>
        <p><b>Email:</b> {funcionario.email}</p>
        <a href="/">Voltar</a>
        """
    return "<p>Usuário não encontrado</p><a href='/'>Voltar</a>"


@app.route("/listar")
@login_required
def listar():
    funcionarios = gerencia.listarFuncionarios()
    return render_template("listar.html", funcionarios=funcionarios)

if __name__ == "__main__":
    app.run(debug=True)
