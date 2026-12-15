"""
Enunciado:
Desarrolla una aplicación web básica con Flask que muestre el uso del sistema de registro (logging).

En el desarrollo web es fundamental tener un buen sistema de registro de eventos,
que permita hacer seguimiento de lo que ocurre en nuestra aplicación. Flask proporciona
un objeto logger integrado (app.logger) que permite registrar mensajes con diferentes
niveles de importancia.

Tu tarea es implementar los siguientes endpoints:

1. `GET /info`: Registra un mensaje de nivel INFO y devuelve un mensaje en texto plano.
2. `GET /warning`: Registra un mensaje de nivel WARNING y devuelve un mensaje en texto plano.
3. `GET /error`: Registra un mensaje de nivel ERROR y devuelve un mensaje en texto plano.
4. `GET /critical`: Registra un mensaje de nivel CRITICAL y devuelve un mensaje en texto plano.

Esta actividad te enseñará a utilizar el sistema de registro de Flask,
una habilidad crucial para el desarrollo y depuración de aplicaciones web.
"""

from flask import Flask, jsonify, request

def create_app():
    """
    Crea y configura la aplicación Flask
    """
    app = Flask(__name__)

    # Configuración básica del logger
    # Por defecto, los mensajes se registrarán en la consola

    # Capçalera per indicar que la resposta és text pla
    TEXTO_PLANO = {"Content-Type": "text/plain; charset=utf-8"}

    @app.route('/info', methods=['GET'])
    def log_info():
        """
        Registra un mensaje de nivel INFO
        """
        app.logger.info("Se ha accedido al endpoint /info")
        return "Mensaje INFO registrado", 200, TEXTO_PLANO

    @app.route('/warning', methods=['GET'])
    def log_warning():
        """
        Registra un mensaje de nivel WARNING
        """
        app.logger.warning("Aviso: se ha accedido al endpoint /warning")
        return "Mensaje WARNING registrado", 200, TEXTO_PLANO

    @app.route('/error', methods=['GET'])
    def log_error():
        """
        Registra un mensaje de nivel ERROR
        """
        app.logger.error("Error simulado en el endpoint /error")
        return "Mensaje ERROR registrado", 200, TEXTO_PLANO

    @app.route('/critical', methods=['GET'])
    def log_critical():
        """
        Registra un mensaje de nivel CRITICAL
        """
        app.logger.critical("Fallo crítico simulado en el endpoint /critical")
        return "Mensaje CRITICAL registrado", 200, TEXTO_PLANO

    @app.route('/status', methods=['GET'])
    def status():
        """
        Endpoint adicional que registra diferentes mensajes según el parámetro de consulta 'level'
        Ejemplo: /status?level=warning
        """
        # Llegim el nivell de la URL (per defecte, "info") en minúscules
        nivel = request.args.get("level", "info").lower()

        # Relacionem cada nivell amb la funció del logger corresponent
        funciones = {
            "info": app.logger.info,
            "warning": app.logger.warning,
            "error": app.logger.error,
            "critical": app.logger.critical,
        }

        if nivel not in funciones:
            return f"Nivel '{nivel}' no válido", 400, TEXTO_PLANO

        funciones[nivel](f"Mensaje de estado con nivel {nivel.upper()}")
        return f"Mensaje {nivel.upper()} registrado", 200, TEXTO_PLANO

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
