"""
Enunciado:
Desarrolla una aplicación web con Flask que procese diferentes tipos MIME (Multipurpose Internet Mail Extensions)
recibidos en solicitudes HTTP. Esta aplicación te permitirá entender cómo recibir y procesar
diferentes formatos de datos enviados por los clientes.

Los tipos MIME son fundamentales en el desarrollo web ya que indican cómo interpretar los datos
recibidos en las solicitudes HTTP. Una API robusta debe poder manejar diversos formatos de entrada.

Tu aplicación debe implementar los siguientes endpoints:

1. `POST /text`: Recibe un texto plano con el tipo MIME `text/plain` y lo devuelve en la respuesta.
   - Ejemplo de uso: Procesar mensajes simples o logs enviados por el cliente.

2. `POST /html`: Recibe un fragmento HTML con el tipo MIME `text/html` y lo devuelve en la respuesta.
   - Ejemplo de uso: Recibir contenido HTML para almacenar o procesar.

3. `POST /json`: Recibe un objeto JSON con el tipo MIME `application/json` y lo devuelve en la respuesta.
   - Ejemplo de uso: Procesar datos estructurados en APIs RESTful.

4. `POST /xml`: Recibe un documento XML con el tipo MIME `application/xml` y lo devuelve en la respuesta.
   - Ejemplo de uso: Procesar configuraciones o datos estructurados en formato XML.

5. `POST /image`: Recibe una imagen con el tipo MIME `image/png` o `image/jpeg` y la guarda en el servidor.
   - Ejemplo de uso: Subir imágenes para un perfil de usuario o una galería.

6. `POST /binary`: Recibe datos binarios con el tipo MIME `application/octet-stream` y confirma su recepción.
   - Ejemplo de uso: Recibir archivos genéricos como PDFs o archivos comprimidos.

Tu tarea es completar la implementación de la función create_app() y de los endpoints solicitados,
asegurándote de identificar correctamente el tipo MIME de cada solicitud y procesarla adecuadamente.

Esta actividad te enseñará cómo recibir y manejar diferentes tipos de datos en solicitudes HTTP,
una habilidad esencial para desarrollar APIs web que interactúan con diversos clientes.
"""

from flask import Flask, jsonify, request, Response
import os
import uuid

def create_app():
    """
    Crea y configura la aplicación Flask
    """
    app = Flask(__name__)

    # Crear un directorio para guardar archivos subidos si no existe
    uploads_dir = os.path.join(app.instance_path, 'uploads')
    os.makedirs(uploads_dir, exist_ok=True)

    def tipo_recibido():
        """
        Devuelve el tipo MIME de la petición sin parámetros extra (como '; charset=utf-8')
        """
        return (request.content_type or "").split(";")[0].strip()

    @app.route('/text', methods=['POST'])
    def post_text():
        """
        Recibe un texto plano con el tipo MIME `text/plain` y lo devuelve en la respuesta.
        """
        if tipo_recibido() != "text/plain":
            return jsonify({"error": "Se esperaba Content-Type text/plain"}), 415

        texto = request.data.decode("utf-8")
        return Response(texto, status=200, content_type="text/plain")

    @app.route('/html', methods=['POST'])
    def post_html():
        """
        Recibe un fragmento HTML con el tipo MIME `text/html` y lo devuelve en la respuesta.
        """
        if tipo_recibido() != "text/html":
            return jsonify({"error": "Se esperaba Content-Type text/html"}), 415

        html = request.data.decode("utf-8")
        return Response(html, status=200, content_type="text/html")

    @app.route('/json', methods=['POST'])
    def post_json():
        """
        Recibe un objeto JSON con el tipo MIME `application/json` y lo devuelve en la respuesta.
        """
        datos = request.get_json(silent=True)
        if datos is None:
            return jsonify({"error": "Se esperaba un JSON válido"}), 400

        return jsonify(datos), 200

    @app.route('/xml', methods=['POST'])
    def post_xml():
        """
        Recibe un documento XML con el tipo MIME `application/xml` y lo devuelve en la respuesta.
        """
        if tipo_recibido() != "application/xml":
            return jsonify({"error": "Se esperaba Content-Type application/xml"}), 415

        xml = request.data.decode("utf-8")
        return Response(xml, status=200, content_type="application/xml")

    @app.route('/image', methods=['POST'])
    def post_image():
        """
        Recibe una imagen con el tipo MIME `image/png` o `image/jpeg` y la guarda en el servidor.
        """
        extensiones = {"image/png": "png", "image/jpeg": "jpg"}
        tipo = tipo_recibido()

        if tipo not in extensiones:
            return jsonify({"error": "Solo se aceptan imágenes PNG o JPEG"}), 415

        datos = request.data
        if not datos:
            return jsonify({"error": "No se ha recibido ninguna imagen"}), 400

        # Nom únic amb uuid, perquè dues imatges no es trepitgin
        nombre = f"{uuid.uuid4().hex}.{extensiones[tipo]}"
        ruta = os.path.join(uploads_dir, nombre)

        # "wb": escriptura en mode binari
        with open(ruta, "wb") as fichero:
            fichero.write(datos)

        return jsonify({"mensaje": "Imagen guardada correctamente", "archivo": nombre}), 200

    @app.route('/binary', methods=['POST'])
    def post_binary():
        """
        Recibe datos binarios con el tipo MIME `application/octet-stream` y confirma su recepción.
        """
        if tipo_recibido() != "application/octet-stream":
            return jsonify({"error": "Se esperaba Content-Type application/octet-stream"}), 415

        datos = request.data
        return jsonify({"mensaje": "Datos binarios recibidos", "tamaño": len(datos)}), 200

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
