from flask import Flask, render_template, request


app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None

    if request.method == "POST":
        try:
            n1 = float(request.form.get("nota1"))
            n2 = float(request.form.get("nota2"))
            n3 = float(request.form.get("nota3"))
            asistencia = float(request.form.get("asistencia"))

            if not (10 <= n1 <= 70 and 10 <= n2 <= 70 and 10 <= n3 <= 70):
                raise ValueError("Las notas deben estar entre 10 y 70")
            if not (0 <= asistencia <= 100):
                raise ValueError("La asistencia debe estar entre 0 y 100")

            promedio = (n1 + n2 + n3) / 3
            estado = "Aprobado" if promedio >= 40 and asistencia >= 75 else "Reprobado"

            resultado = {
                "promedio": round(promedio, 2),
                "estado": estado,
                "asistencia": asistencia
            }

        except:
            error = "Error en los datos ingresados"

    return render_template("eje1.html", resultado=resultado, error=error)

@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    resultado = None
    error = None

    if request.method == "POST":
        nombre1 = request.form.get("nombre1", "").strip()
        nombre2 = request.form.get("nombre2", "").strip()
        nombre3 = request.form.get("nombre3", "").strip()

        # Validaciones
        if not nombre1 or not nombre2 or not nombre3:
            error = "Debes ingresar los 3 nombres."
        elif len({nombre1.lower(), nombre2.lower(), nombre3.lower()}) != 3:
            error = "Los 3 nombres deben ser diferentes."
        else:
            nombres = [nombre1, nombre2, nombre3]
            nombre_mas_largo = max(nombres, key=len)
            resultado = {
                "nombre": nombre_mas_largo,
                "cantidad": len(nombre_mas_largo)
            }

    return render_template("eje2.html", resultado=resultado, error=error)



if __name__ == "__main__":
    app.run(debug=True)
