from flask import Blueprint, render_template, request, redirect, url_for, session, jsonify
import requests

from models import db
from models.tarefa import Tarefa
from models.usuario import Usuario

tarefas_bp = Blueprint("tarefas", __name__)


@tarefas_bp.route("/login")
def login():
    if "usuario_id" in session:
        return redirect(url_for("tarefas.dashboard"))

    return render_template("login.html")


@tarefas_bp.route("/login", methods=["POST"])
def entrar():

    email = request.form["email"]
    senha = request.form["senha"]

    usuario = Usuario.query.filter_by(email=email).first()

    if usuario and usuario.senha == senha:

        session["usuario_id"] = usuario.id
        session["nome"] = usuario.nome

        return redirect(url_for("tarefas.dashboard"))

    return render_template(
        "login.html",
        erro="E-mail ou senha incorretos."
    )


@tarefas_bp.route("/cadastro")
def cadastro():
    return render_template("cadastro.html")


@tarefas_bp.route("/salvar_usuario", methods=["POST"])
def salvar_usuario():

    nome = request.form["nome"]
    email = request.form["email"]
    senha = request.form["senha"]

    usuario = Usuario(
        nome=nome,
        email=email,
        senha=senha
    )

    db.session.add(usuario)
    db.session.commit()

    return redirect(url_for("tarefas.login"))


@tarefas_bp.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("tarefas.login"))


@tarefas_bp.route("/dashboard")
def dashboard():

    if "usuario_id" not in session:
        return redirect(url_for("tarefas.login"))

    tarefas = Tarefa.query.filter_by(
        usuario_id=session["usuario_id"]
    ).all()

    frase = "Não foi possível carregar a frase."

    try:
        resposta = requests.get(
            "https://api.adviceslip.com/advice"
        )

        if resposta.ok:
            frase = resposta.json()["slip"]["advice"]

    except:
        pass

    return render_template(
        "dashboard.html",
        tarefas=tarefas,
        nome=session["nome"],
        frase=frase
    )


@tarefas_bp.route("/nova_tarefa")
def nova_tarefa():

    if "usuario_id" not in session:
        return redirect(url_for("tarefas.login"))

    return render_template("nova_tarefa.html")


@tarefas_bp.route("/salvar", methods=["POST"])
def salvar():

    tarefa = Tarefa(
        titulo=request.form["titulo"],
        descricao=request.form["descricao"],
        status=request.form["status"],
        usuario_id=session["usuario_id"]
    )

    db.session.add(tarefa)
    db.session.commit()

    return redirect(url_for("tarefas.dashboard"))


@tarefas_bp.route("/editar/<int:id>")
def editar(id):

    tarefa = Tarefa.query.get_or_404(id)

    return render_template(
        "editar.html",
        tarefa=tarefa
    )


@tarefas_bp.route("/atualizar/<int:id>", methods=["POST"])
def atualizar(id):

    tarefa = Tarefa.query.get_or_404(id)

    tarefa.titulo = request.form["titulo"]
    tarefa.descricao = request.form["descricao"]
    tarefa.status = request.form["status"]

    db.session.commit()

    return redirect(url_for("tarefas.dashboard"))


@tarefas_bp.route("/excluir/<int:id>")
def excluir(id):

    tarefa = Tarefa.query.get_or_404(id)

    db.session.delete(tarefa)
    db.session.commit()

    return redirect(url_for("tarefas.dashboard"))


@tarefas_bp.route("/filtro/<status>")
def filtro(status):

    if status == "todas":

        tarefas = Tarefa.query.filter_by(
            usuario_id=session["usuario_id"]
        ).all()

    else:

        tarefas = Tarefa.query.filter_by(
            usuario_id=session["usuario_id"],
            status=status
        ).all()

    lista = []

    for tarefa in tarefas:

        lista.append({
            "id": tarefa.id,
            "titulo": tarefa.titulo,
            "descricao": tarefa.descricao,
            "status": tarefa.status
        })

    return jsonify(lista)


@tarefas_bp.route("/dados_grafico")
def dados_grafico():

    tarefas = Tarefa.query.filter_by(
        usuario_id=session["usuario_id"]
    ).all()

    pendentes = 0
    andamento = 0
    concluidas = 0

    for tarefa in tarefas:

        if tarefa.status == "Pendente":
            pendentes += 1

        elif tarefa.status == "Em andamento":
            andamento += 1

        elif tarefa.status == "Concluída":
            concluidas += 1

    return jsonify({
        "Pendente": pendentes,
        "Em andamento": andamento,
        "Concluída": concluidas
    })