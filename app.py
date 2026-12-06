import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, url_for
from sqlalchemy.engine import URL

import proyecto
from formularios import ArticuloForm
from modelos import Articulo, db
from resumen import resumir


def create_app(config=None):
    load_dotenv(Path(__file__).with_name(".env"))
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY=os.getenv("SECRET_KEY"),
        SQLALCHEMY_DATABASE_URI=URL.create(
            "mysql+pymysql",
            username=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            host=os.getenv("DB_HOST", "127.0.0.1"),
            port=int(os.getenv("DB_PORT", "3306")),
            database=os.getenv("DB_NAME", "inventario_curso"),
            query={"charset": "utf8mb4"},
        ),
        SQLALCHEMY_ENGINE_OPTIONS={"pool_pre_ping": True},
    )
    if config:
        app.config.update(config)
    if not app.secret_key:
        raise RuntimeError("Configura SECRET_KEY en el archivo .env.")
    db.init_app(app)
    app.jinja_env.globals["proyecto"] = proyecto

    @app.get("/")
    def listar():
        bajas = request.args.get("bajas") == "1"
        articulos = db.session.scalars(db.select(Articulo).order_by(Articulo.id))
        filas, registros, unidades = resumir(articulos, bajas)
        return render_template("lista.html", filas=filas, registros=registros,
                               unidades=unidades, bajas=bajas)

    @app.route("/nuevo", methods=["GET", "POST"])
    @app.route("/editar/<int:id>", methods=["GET", "POST"])
    def guardar(id=None):
        articulo = Articulo() if id is None else db.get_or_404(Articulo, id)
        form = ArticuloForm(obj=articulo)
        if form.validate_on_submit():
            form.populate_obj(articulo)
            db.session.add(articulo)
            db.session.commit()
            flash("Artículo guardado.")
            return redirect(url_for("listar"))
        return render_template("formulario.html", form=form, editando=id is not None)

    return app
