# Inventario de libros con Flask

**Proyecto final de Backend Development · Ediel Perez**

Una persona a cargo de una biblioteca puede identificar qué títulos tienen pocos ejemplares y decidir cuáles reponer. Una fila representa un título. La cantidad indica cuántos ejemplares hay, y cero identifica un título agotado.

## Instalación en macOS

Se requiere Python 3.10 o posterior y un servidor MySQL 8.0.16 o posterior, o MariaDB. Las pruebas de este proyecto usan Python 3.12, Flask 3.1 y MariaDB 11.8.

1. Descomprime el ZIP. Abre la carpeta `proyecto` en VS Code y ejecuta en la terminal:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   cp .env.ejemplo .env
   python -c 'import secrets; print(secrets.token_hex(32))'
   ```

2. Copia la clave impresa en `SECRET_KEY` dentro de `.env`. Escribe en ese archivo el usuario, la contraseña, el host y el puerto del servidor de tu curso. Si la contraseña contiene espacios o símbolos como `#`, enciérrala entre comillas.
3. Inicia el servidor SQL y ejecuta `sql/crear.sql` completo en MySQL Workbench o en tu cliente SQL. Desde la terminal también puedes ejecutarlo así, reemplazando el usuario y el puerto si corresponde:

   ```sh
   mysql -h 127.0.0.1 -P 3306 -u root -p < sql/crear.sql
   ```

   En MariaDB puedes usar `mariadb` en lugar de `mysql`. Si usas una base asignada por el curso, ajusta el nombre en el script y en `DB_NAME`. Si la base ya existe y tu usuario solo tiene permisos dentro de ella, ejecuta la creación de la tabla después de seleccionarla.

4. Arranca Flask y abre <http://127.0.0.1:5000>.

   ```sh
   python -m flask --app app run
   ```

En Windows PowerShell, usa `py -m venv .venv`, activa con `.\.venv\Scripts\Activate.ps1` y copia la plantilla con `Copy-Item .env.ejemplo .env`. Puedes ejecutar el SQL desde Workbench.

## Datos de práctica

La tabla recién creada está vacía. Registra estos tres libros mediante el formulario. Las cantidades de esta tabla se usan al empezar las pruebas.

| Título del libro | Casa Editora/Autor | Cantidad inicial |
| --- | --- | ---: |
| Atlas del cielo | I. Vega | 2 |
| Redes básicas | M. Sol | 0 |
| Python práctico | L. Luz | 5 |

Para recrear la demostración del video, empieza solo con Redes básicas y Python práctico. Registra Atlas del cielo en el video.

## Flujo de la aplicación

- `GET /` consulta todos los libros. `GET /?bajas=1` muestra solo cantidades entre 0 y 2, inclusive.
- `GET /nuevo` abre un formulario vacío. `GET /editar/<id>` carga el formulario con los datos actuales.
- En el envío por POST, Flask-WTF verifica el token del formulario, limpia los espacios de ambos extremos de los textos y valida que la cantidad sea un entero entre 0 y 999. `InputRequired` acepta el cero. En SQL, la restricción de la tabla también impone ese intervalo.
- SQLAlchemy guarda los datos con `commit()` y Flask redirige a la lista. La recarga repite el GET, por lo que no vuelve a enviar el formulario. Jinja2 genera una fila por cada registro visible.
- `resumen.py` cuenta las filas que pasan el filtro y suma sus cantidades. Si se cambiara el límite inclusivo por uno que excluyera el 2, fallaría la prueba de existencias bajas con la cantidad 2.

## Pruebas de aceptación

| Caso | Entrada o acción | Esperado | Observado |
| --- | --- | --- | --- |
| Vista inicial | Abrir la lista con cantidades 2, 0 y 5. | 3 registros y 7 unidades. | 3 registros y 7 unidades. |
| Límite bajo | Abrir Ver existencias bajas. | Filas de 0 y 2. Total de 2 registros y 2 unidades. | Aparecieron Redes básicas y Atlas del cielo. 2 registros y 2 unidades. |
| Entrada inválida | Intentar guardar con −1, 1000, 1.5 o un título de solo espacios. | Error junto al campo y el mismo inventario de 3 registros. | Los cuatro envíos mostraron un error junto al campo. El inventario conservó los 3 registros. |
| Corrección | Editar Atlas del cielo de 2 a 4. | Lista completa de 3 registros y 9 unidades. En bajas, 1 registro y 0 unidades. El ID se conserva. | Ambas vistas coincidieron. El enlace de edición conservó el mismo ID. |
| Persistencia | Detener Flask, iniciarlo y consultar la tabla en SQL. | Siguen las 3 filas y Atlas del cielo conserva 4. | El listado recuperó los 3 registros y SQL confirmó la cantidad 4. |
| Teclado | Recorrer el formulario con Tab y enviar el título vacío, dejando otro texto y cantidad 0. | Foco visible, error junto al título y datos restantes conservados. | Tab llegó a todos los campos y a Guardar. El error apareció junto al título y se conservaron los demás valores. |

## Contraste con SQL

Después de cambiar Atlas del cielo a 4, ejecuta estas consultas en la base seleccionada:

```sql
SELECT id, nombre, cantidad FROM articulo ORDER BY id;

SELECT COUNT(*) AS registros,
       COALESCE(SUM(cantidad), 0) AS unidades
FROM articulo
WHERE cantidad <= 2;
```

La segunda consulta devuelve **1 registro y 0 unidades**, igual que la vista filtrada. `COUNT(*)` cuenta los títulos visibles. `SUM(cantidad)` suma los ejemplares de esos títulos y `COALESCE` convierte el resultado nulo de una selección vacía en cero.
