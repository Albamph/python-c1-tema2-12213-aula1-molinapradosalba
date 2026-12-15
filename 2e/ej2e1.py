"""
Enunciado:
Desarrolla una aplicación web con Flask que demuestre diferentes formas de acceder a la
información enviada en las solicitudes HTTP. Esta aplicación te permitirá entender cómo
procesar diferentes tipos de datos proporcionados por los clientes.

Tu aplicación debe implementar los siguientes endpoints:

1. `GET /headers`: Devuelve los encabezados (headers) de la solicitud en formato JSON.
   - Muestra información como User-Agent, Accept-Language, etc.

2. `GET /browser`: Analiza el encabezado User-Agent y devuelve información sobre:
   - El navegador que está usando el cliente
   - El sistema operativo
   - Si es un dispositivo móvil o no

3. `POST /echo`: Acepta cualquier tipo de datos y devuelve exactamente los mismos datos
   en la misma forma que fueron enviados. Debe manejar:
   - JSON
   - Datos de formulario (form data)
   - Texto plano

4. `POST /validate-id`: Valida un documento de identidad según estas reglas:
   - Debe recibir un JSON con un campo "id_number"
   - El ID debe tener exactamente 9 caracteres
   - Los primeros 8 caracteres deben ser dígitos
   - El último carácter debe ser una letra
   - Devuelve JSON indicando si es válido o no

Esta actividad te enseñará cómo acceder y manipular datos de las solicitudes HTTP,
una habilidad fundamental para crear APIs robustas y aplicaciones web interactivas.
"""

from flask import Flask, jsonify, request, Response
import re

def create_app():
    """
    Crea y configura la aplicación Flask
    """
    app = Flask(__name__)

    @app.route('/headers', methods=['GET'])
    def get_headers():
        """
        Devuelve los encabezados (headers) de la solicitud en formato JSON.
        Convierte el objeto headers de la solicitud en un diccionario.
        """
        # request.headers no és un diccionari normal: el convertim amb dict()
        return jsonify(dict(request.headers)), 200

    @app.route('/browser', methods=['GET'])
    def get_browser_info():
        """
        Analiza el encabezado User-Agent y devuelve información sobre el navegador,
        sistema operativo y si es un dispositivo móvil.
        """
        user_agent = request.headers.get("User-Agent", "")

        # Navegador: l'ordre importa! Chrome també escriu "Safari" al seu User-Agent,
        # i Edge també escriu "Chrome". Per això comprovem primer els més concrets.
        if "Edg" in user_agent:
            navegador = "Edge"
        elif "Firefox" in user_agent:
            navegador = "Firefox"
        elif "Chrome" in user_agent:
            navegador = "Chrome"
        elif "Safari" in user_agent:
            navegador = "Safari"
        else:
            navegador = "Desconocido"

        # Sistema operatiu: també importa l'ordre. L'iPhone escriu "like Mac OS X",
        # i Android es basa en Linux.
        if "iPhone" in user_agent or "iPad" in user_agent:
            sistema = "iOS (iPhone/iPad)"
        elif "Android" in user_agent:
            sistema = "Android"
        elif "Windows" in user_agent:
            sistema = "Windows"
        elif "Mac OS X" in user_agent or "Macintosh" in user_agent:
            sistema = "macOS"
        elif "Linux" in user_agent:
            sistema = "Linux"
        else:
            sistema = "Desconocido"

        # És mòbil si apareix alguna d'aquestes paraules
        es_movil = any(paraula in user_agent for paraula in ["Mobile", "Android", "iPhone"])

        return jsonify({
            "browser": navegador,
            "os": sistema,
            "is_mobile": es_movil,
            "user_agent": user_agent
        }), 200

    @app.route('/echo', methods=['POST'])
    def echo():
        """
        Devuelve exactamente los mismos datos que recibe.
        Debe detectar el tipo de contenido y procesarlo adecuadamente.
        """
        tipo = request.content_type or ""

        if request.is_json:
            # JSON: el tornem com a JSON
            return jsonify(request.get_json()), 200

        if tipo.startswith("application/x-www-form-urlencoded") or tipo.startswith("multipart/form-data"):
            # Formulari: el tornem com a JSON (diccionari normal)
            return jsonify(request.form.to_dict()), 200

        # Qualsevol altra cosa (per exemple, text pla): la tornem tal qual,
        # amb el mateix tipus de contingut que ens han enviat
        return Response(request.data, status=200, content_type=tipo or "text/plain")

    @app.route('/validate-id', methods=['POST'])
    def validate_id():
        """
        Valida un documento de identidad según reglas específicas:
        - Debe tener exactamente 9 caracteres
        - Los primeros 8 caracteres deben ser dígitos
        - El último carácter debe ser una letra
        """
        datos = request.get_json(silent=True)

        # Si no hi ha JSON o falta el camp, és una petició mal feta: 400
        if not datos or "id_number" not in datos:
            return jsonify({"error": "Falta el campo 'id_number'"}), 400

        id_number = str(datos["id_number"])

        # 8 dígits seguits d'una lletra, i res més
        es_valido = re.fullmatch(r"\d{8}[A-Za-z]", id_number) is not None

        return jsonify({"id_number": id_number, "valid": es_valido}), 200

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
