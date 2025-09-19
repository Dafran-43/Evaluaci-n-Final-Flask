from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "cambia-esta-clave-en-produccion"

PRECIO_TARRO = 9000

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "POST":
        nombre = (request.form.get("nombre") or "").strip()
        edad_txt = (request.form.get("edad") or "").strip()
        tarros_txt = (request.form.get("tarros") or "").strip()

        if not nombre:
            flash("Debes ingresar un nombre.", "error")
            return redirect(url_for("ejercicio1"))
        try:
            edad = int(edad_txt)
            tarros = int(tarros_txt)
        except ValueError:
            flash("Edad y cantidad de tarros deben ser números enteros.", "error")
            return redirect(url_for("ejercicio1"))

        if edad < 0:
            flash("La edad no puede ser negativa.", "error")
            return redirect(url_for("ejercicio1"))
        if tarros <= 0:
            flash("La cantidad de tarros debe ser mayor a 0.", "error")
            return redirect(url_for("ejercicio1"))

        total_sin_desc = tarros * PRECIO_TARRO

        if edad < 18:
            desc_pct = 0.0
        elif 18 <= edad <= 30:
            desc_pct = 0.15
        else:
            desc_pct = 0.25

        monto_desc = round(total_sin_desc * desc_pct, 0)
        total_pagar = int(total_sin_desc - monto_desc)

        return render_template(
            "ejercicio1.html",
            resultado=True,
            nombre=nombre,
            edad=edad,
            tarros=tarros,
            total_sin_desc=total_sin_desc,
            desc_pct=int(desc_pct*100),
            monto_desc=monto_desc,
            total_pagar=total_pagar
        )

    return render_template("ejercicio1.html", resultado=False)

@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    usuarios = {
        "juan": {"password": "admin", "rol": "administrador"},
        "pepe": {"password": "user", "rol": "usuario"}
    }
    if request.method == "POST":
        user = (request.form.get("usuario") or "").strip().lower()
        pwd = (request.form.get("password") or "").strip()

        if user in usuarios and usuarios[user]["password"] == pwd:
            rol = usuarios[user]["rol"]
            mensaje = f"Bienvenido {rol} {user}"
            return render_template("ejercicio2.html", resultado=True, correcto=True, mensaje=mensaje)
        else:
            mensaje = "Usuario o contraseña incorrectos."
            return render_template("ejercicio2.html", resultado=True, correcto=False, mensaje=mensaje)

    return render_template("ejercicio2.html", resultado=False)

if __name__ == "__main__":
    # Recuerda: en producción NO usar debug=True
    app.run(debug=True)
