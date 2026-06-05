from flask import Flask

app = Flask(__name__)

# Ruta principal
@app.route('/')
def inicio():
    return "Bienvenido a la Institución Educativa"

# Ruta carrera
@app.route('/carrera')
def carrera():
    return "Ingeniería en Software"

# Ruta profesor
@app.route('/profesor')
def profesor():
    return "Docente: Juan Pérez"

# Ruta estudiante
@app.route('/estudiante/<nombre>')
def estudiante(nombre):
    return f"Bienvenido {nombre}"

if __name__ == '__main__':
    app.run(debug=True)