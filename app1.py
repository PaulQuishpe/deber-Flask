from flask import Flask

app = Flask(__name__)

# Función para generar páginas con el mismo estilo
def plantilla(titulo, contenido):
    return f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>{titulo}</title>
        <style>
            * {{
                margin: 0;
                padding: 0;
                box-sizing: border-box;
                font-family: 'Segoe UI', sans-serif;
            }}

            body {{
                background: linear-gradient(135deg, #1e3c72, #2a5298);
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
            }}

            .contenedor {{
                width: 80%;
                max-width: 800px;
                background: white;
                border-radius: 20px;
                padding: 40px;
                text-align: center;
                box-shadow: 0 15px 30px rgba(0,0,0,0.3);
            }}

            h1 {{
                color: #1e3c72;
                margin-bottom: 20px;
            }}

            p {{
                font-size: 20px;
                color: #555;
                margin-bottom: 20px;
            }}

            .menu {{
                margin-top: 30px;
            }}

            .menu a {{
                display: inline-block;
                margin: 10px;
                padding: 12px 20px;
                text-decoration: none;
                color: white;
                background: #1e3c72;
                border-radius: 10px;
                transition: 0.3s;
            }}

            .menu a:hover {{
                background: #2a5298;
                transform: scale(1.05);
            }}

            .footer {{
                margin-top: 30px;
                color: #888;
                font-size: 14px;
            }}
        </style>
    </head>
    <body>
        <div class="contenedor">
            <h1>{titulo}</h1>
            {contenido}

            <div class="menu">
                <a href="/">🏠 Inicio</a>
                <a href="/carrera">📚 Carrera</a>
                <a href="/profesor">👨‍🏫 Profesor</a>
                <a href="/estudiante/Paul">🎓 Estudiante</a>
            </div>

            <div class="footer">
                Aplicación Flask - Programación Orientada a Objetos
            </div>
        </div>
    </body>
    </html>
    """


@app.route('/')
def inicio():
    return plantilla(
        "🎓 Institución Educativa",
        """
        <p>Bienvenido al sistema académico.</p>
        <p>Esta aplicación fue desarrollada utilizando Flask.</p>
        """
    )


@app.route('/carrera')
def carrera():
    return plantilla(
        "📚 Carrera",
        """
        <p><strong>Ingeniería en Software</strong></p>
        <p>Formación en desarrollo de aplicaciones, bases de datos,
        inteligencia artificial y tecnologías web.</p>
        """
    )


@app.route('/profesor')
def profesor():
    return plantilla(
        "👨‍🏫 Profesor",
        """
        <p><strong>Ing. Juan Pérez</strong></p>
        <p>Docente de Programación Orientada a Objetos y Desarrollo Web.</p>
        """
    )


@app.route('/estudiante/<nombre>')
def estudiante(nombre):
    return plantilla(
        f"🎉 Bienvenido {nombre}",
        f"""
        <p>Estimado estudiante <strong>{nombre}</strong>.</p>
        <p>Te damos la bienvenida a nuestra institución educativa.</p>
        <p>Te deseamos muchos éxitos en tu formación profesional.</p>
        """
    )


if __name__ == '__main__':
    app.run(debug=True)