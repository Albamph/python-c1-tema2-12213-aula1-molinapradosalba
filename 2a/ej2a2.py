"""
Enunciado:
Desarrolla una API REST básica utilizando la biblioteca http.server de Python con un endpoint que devuelve información sobre productos.

Tu tarea es implementar el siguiente endpoint:

`GET /product/<id>`: Devuelve información sobre un producto específico por su ID.
- Si el producto existe, devuelve los datos del producto con código 200 (OK).
- Si el producto no existe, devuelve un mensaje de error con código 404 (Not Found).

Requisitos:
- Utiliza la lista de productos proporcionada.
- Devuelve las respuestas en formato JSON.
- Asegúrate de utilizar los códigos de estado HTTP apropiados.

Ejemplo:
1. Una solicitud `GET /product/1` debe devolver los datos del producto con ID 1 y código 200.
2. Una solicitud `GET /product/999` debe devolver un mensaje de error con código 404.
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import re

# Lista de productos predefinida
products = [
    {"id": 1, "name": "Laptop", "price": 999.99},
    {"id": 2, "name": "Smartphone", "price": 699.99},
    {"id": 3, "name": "Tablet", "price": 349.99}
]


class ProductAPIHandler(BaseHTTPRequestHandler):
    """
    Manejador de peticiones HTTP para la API de productos
    """

    def do_GET(self):
        """
        Método que se ejecuta cuando se recibe una petición GET.
        Debes implementar la lógica para responder a la petición GET en la ruta /product/<id>
        con los datos del producto en formato JSON si existe, o un error 404 si no existe.
        """
        # Implementa aquí la lógica para responder a las peticiones GET
        # 1. Usa una expresión regular para verificar si la ruta coincide con /product/<id>
        # 2. Si coincide, extrae el ID del producto de la ruta
        # 3. Busca el producto en la lista
        # 4. Si el producto existe, devuélvelo en formato JSON con código 200
        # 5. Si el producto no existe, devuelve un mensaje de error con código 404
        # Comprovem si la ruta té la forma /product/<número>
        coincidencia = re.match(r"^/product/(\d+)$", self.path)

        if coincidencia:
            # Agafem el número que hi ha dins dels parèntesis i el passem a enter
            producto_id = int(coincidencia.group(1))

            # Busquem el producte amb aquest ID (None si no existeix)
            producto = next((p for p in products if p["id"] == producto_id), None)

            if producto:
                # El producte existeix: 200 amb les seves dades
                self._enviar_json(200, producto)
            else:
                # El producte no existeix: 404
                self._enviar_json(404, {"error": f"Producto {producto_id} no encontrado"})
        else:
            # La ruta no té la forma /product/<id>: 404
            self._enviar_json(404, {"error": "Ruta no encontrada"})

    def _enviar_json(self, codigo, datos):
        """
        Método auxiliar para enviar una respuesta JSON con el código indicado
        """
        # Codi d'estat, capçalera JSON, final de capçaleres i contingut
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(datos).encode("utf-8"))

def create_server(host="localhost", port=8000):
    """
    Crea y configura el servidor HTTP
    """
    server_address = (host, port)
    httpd = HTTPServer(server_address, ProductAPIHandler)
    return httpd

def run_server(server):
    """
    Inicia el servidor HTTP
    """
    print(f"Servidor iniciado en http://{server.server_name}:{server.server_port}")
    server.serve_forever()

if __name__ == '__main__':
    server = create_server()
    run_server(server)
