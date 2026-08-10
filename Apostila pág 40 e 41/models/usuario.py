from . import db
from .base import ModeloBase

class Usuario(ModeloBase):
    __tablename__ = "usuarios"

    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    senha = db.Column(db.String(200), nullable=False)
