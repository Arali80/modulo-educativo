import flask
# utilizamos la variable "_name_" de Python que identifica el archivo actual
app = flask.Flask(__name__)
# usamos un decorator para que se registre una funsión
# indicando la ruta principal
@app.route("/")
def inicio():
    nombre = "Araceli"
    curso = "Prácticas Profesionalizantes"

    return flask.render_template(
        "index.html", nombre = nombre,
        curso = curso
    )
app.run()