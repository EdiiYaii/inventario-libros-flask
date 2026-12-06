from flask_wtf import FlaskForm
from wtforms import IntegerField, StringField
from wtforms.validators import DataRequired, InputRequired, Length, NumberRange

import proyecto


def limpiar(valor):
    return valor.strip() if valor is not None else None


class ArticuloForm(FlaskForm):
    nombre = StringField(proyecto.NOMBRE, filters=[limpiar], validators=[
        DataRequired("Escribe el título del libro."),
        Length(max=80, message="Usa hasta 80 caracteres."),
    ])
    detalle = StringField(proyecto.DETALLE, filters=[limpiar], validators=[
        DataRequired("Escribe la casa editora o el autor."),
        Length(max=80, message="Usa hasta 80 caracteres."),
    ])
    cantidad = IntegerField("Cantidad", validators=[
        InputRequired("Escribe la cantidad."),
        NumberRange(min=0, max=999, message="Escribe un entero entre 0 y 999."),
    ])
