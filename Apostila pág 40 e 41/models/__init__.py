from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .tarefa import Tarefa
from .usuario import Usuario
