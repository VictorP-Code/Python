from flask import Flask, redirect, url_for
from models import db
from controllers.tarefas_controller import tarefas_bp

app = Flask(
    __name__,
    template_folder="views/templates",
    static_folder="views/static"
)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tarefas.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "atividade-flask"

db.init_app(app)
app.register_blueprint(tarefas_bp)

with app.app_context():
    db.create_all()


@app.route("/")
def inicio():
    return redirect(url_for("tarefas.login"))


if __name__ == "__main__":
    app.run(debug=True)