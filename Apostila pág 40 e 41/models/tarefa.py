from . import db
from .base import ModeloBase

class Tarefa(ModeloBase):
    __tablename__ = "tarefas"

    titulo = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.String(300), nullable=False)
    status = db.Column(db.String(30), nullable=False)
    usuario_id = db.Column(db.Integer, nullable=False)
