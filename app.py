from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    promedio = None
    estado = None
    error = None
    form_data = {}

    if request.method == "POST":
        form_data = request.form.to_dict()

        try:
            n1 = float(form_data.get("nota1", 0))
            n2 = float(form_data.get("nota2", 0))
            n3 = float(form_data.get("nota3", 0))
            asistencia = float(form_data.get("asistencia", 0))

            if not (10 <= n1 <= 70 and 10 <= n2 <= 70 and 10 <= n3 <= 70
                    and 0 <= asistencia <= 100):
                error = "Las notas deben estar entre 10 y 70 y la asistencia entre 0 y 100."
            else:
                promedio = round((n1 + n2 + n3) / 3, 1)
                if promedio >= 40 and asistencia >= 75:
                    estado = "APROBADO"
                else:
                    estado = "REPROBADO"

        except ValueError:
            error = "Debes ingresar solo números en todos los campos."

    return render_template(
        "ejercicio1.html",
        promedio=promedio,
        estado=estado,
        error=error,
        form_data=form_data
    )


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    nombre_maximo = None
    cantidad = None
    form_data = {}

    if request.method == "POST":
        form_data = request.form.to_dict()

        n1 = form_data.get("nombre1", "").strip()
        n2 = form_data.get("nombre2", "").strip()
        n3 = form_data.get("nombre3", "").strip()

        nombres = [n1, n2, n3]
        nombres_no_vacios = [n for n in nombres if n]

        if nombres_no_vacios:
            nombre_maximo = max(nombres_no_vacios, key=len)
            cantidad = len(nombre_maximo)

    return render_template(
        "ejercicio2.html",
        nombre_maximo=nombre_maximo,
        cantidad=cantidad,
        form_data=form_data
    )


if __name__ == "__main__":
    app.run(debug=True)
