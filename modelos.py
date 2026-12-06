from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Articulo(db.Model):
    __tablename__ = "articulo"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(80), nullable=False)
    detalle = db.Column(db.String(80), nullable=False)
    cantidad = db.Column(db.Integer, nullable=False)
    __table_args__ = (
        db.CheckConstraint("cantidad BETWEEN 0 AND 999", name="ck_articulo_cantidad"),
    )
