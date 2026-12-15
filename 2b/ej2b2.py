"""
Enunciado:
Desarrolla una aplicación web básica con Flask que responda a diferentes peticiones GET.
La aplicación debe tener los siguientes endpoints:

1. `GET /hello`: Devuelve un mensaje de saludo en texto plano con el contenido "¡Hola mundo!".
2. `GET /goodbye`: Devuelve un mensaje de despedida en texto plano con el contenido "¡Adiós mundo!".
3. `GET /greet/<nombre>`: Devuelve un mensaje personalizado en texto plano con el contenido "¡Hola, <nombre>!", donde <nombre> es un parámetro dinámico.

Tu tarea es completar la implementación de la función create_app() y de los endpoints solicitados.

Nota: Si deseas cambiar el idioma del ejercicio, edita el archivo de prueba correspondiente.
"""

from flask import Flask

def create_app():
    """
    Crea y configura la aplicación Flask
    """
    app = Flask(__name__)

    # Ruta 1: /hello
    @app.route('/hello', methods=['GET'])
    def hello():
        return "¡Hola mundo!"

    # Ruta 2: /goodbye
    @app.route('/goodbye', methods=['GET'])
    def goodbye():
        return "¡Adiós mundo!"

    # Ruta 3: /greet/<nombre>, amb un paràmetre de ruta
    @app.route('/greet/<nombre>', methods=['GET'])
    def greet(nombre):
        # Flask posa el tros de l'adreça a la variable "nombre"
        return f"¡Hola, {nombre}!"

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
