from flask import Flask, render_template, request, redirect, url_for, flash, session

app = Flask(__name__)
app.config['SECRET_KEY'] = 'TIAMIOSSOTT12'


@app.route('/')
def base():
    return render_template("formulario.html")

@app.route('/form')
def form():
    return render_template("formulario.html")

@app.route('/clasificador')
def clasi():
    return render_template("clasificar.html")

@app.route('/clasiLista', methods=["GET", "POST"])
def lista():
    if request.method == "POST":
        nombre = request.form["nombre"]
        grasas = float(request.form["grasas"])
        proteinas = float(request.form["proteinas"])
        carbohidratos = float(request.form["carbohidratos"])
        
        grasasT = grasas * 9
        proteT = proteinas * 4
        carboT = carbohidratos * 4
        
        alimento = {
            'nombre': nombre,
            'grasas': grasas,
            'proteinas': proteinas,
            'carbohidratos': carbohidratos
        }
        
        return render_template("clasificar.html", grasasT, proteT, carboT, nombre)
        
        
    return render_template("form.html")





if __name__ == "__main__":
    app.run(debug=True)