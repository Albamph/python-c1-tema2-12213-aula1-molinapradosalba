"""
Enunciado:
Desarrolla una API REST básica utilizando la biblioteca http.server de Python con un endpoint que devuelve información sobre productos en formato XML.

Tu tarea es implementar el siguiente endpoint:

`GET /product/<id>`: Devuelve información sobre un producto específico por su ID.
- Si el producto existe, devuelve los datos del producto en formato XML con código 200 (OK).
- Si el producto no existe, devuelve un mensaje de error con código 404 (Not Found).

Requisitos:
- Utiliza la lista de productos proporcionada.
- Devuelve las respuestas en formato XML.
- Asegúrate de utilizar los códigos de estado HTTP apropiados.

Ejemplo:
1. Una solicitud `GET /product/1` debe devolver los datos del producto con ID 1 en formato XML y código 200.
2. Una solicitud `GET /product/999` debe devolver un mensaje de error con código 404.
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import re
import xml.etree.ElementTree as ET
from xml.dom import minidom

# Lista de productos predefinida
products = [
    {"id": 1, "name": "Laptop", "price": 999.99},
    {"id": 2, "name": "Smartphone", "price": 699.99},
    {"id": 3, "name": "Tablet", "price": 349.99}
]

def dict_to_xml(tag, d):
    """
    Convierte un diccionario en un elemento XML
    """
    elem = ET.Element(tag)
    for key, val in d.items():
        child = ET.SubElement(elem, key)
        child.text = str(val)
    return elem

def prettify(elem):
    """
    Devuelve una cadena XML formateada bonita
    """
    rough_string = ET.tostring(elem, 'utf-8')
    reparsed = minidom.parseString(rough_string)
    return reparsed.toprettyxml(indent="  ").encode()

class ProductAPIHandler(BaseHTTPRequestHandler):
    """
    Manejador de peticiones HTTP para la API de productos en XML
    """

    def do_GET(self):
        """
        Método que se ejecuta cuando se recibe una petición GET.
        Debes implementar la lógica para responder a la petición GET en la ruta /product/<id>
        con los datos del producto en formato XML si existe, o un error 404 si no existe.
        """
        # Implementa aquí la lógica para responder a las peticiones GET
        # 1. Usa una expresión regular para verificar si la ruta coincide con /product/<id>
        # 2. Si coincide, extrae el ID del producto de la ruta
        # 3. Busca el producto en la lista
        # 4. Si el producto existe:
        #    a. Convierte el producto a XML usando dict_to_xml y prettify
        #    b. Devuelve el XML con código 200 y Content-Type application/xml
        # 5. Si el producto no existe, devuelve un mensaje de error XML con código 404
        # Comprovem si la ruta té la forma /product/<número>
        coincidencia = re.match(r"^/product/(\d+)$", self.path)

        if coincidencia:
            producto_id = int(coincidencia.group(1))
            producto = next((p for p in products if p["id"] == producto_id), None)

            if producto:
                # Convertim el producte a XML amb l'etiqueta <product>
                xml = prettify(dict_to_xml("product", producto))
                self._enviar_xml(200, xml)
            else:
                # Error en XML amb l'etiqueta <error>
                error = dict_to_xml("error", {"message": f"Producto {producto_id} no encontrado"})
                self._enviar_xml(404, prettify(error))
        else:
            # Ruta invàlida: també error en XML
            error = dict_to_xml("error", {"message": "Ruta no encontrada"})
            self._enviar_xml(404, prettify(error))

    def _enviar_xml(self, codigo, xml_bytes):
        """
        Método auxiliar para enviar una respuesta XML con el código indicado
        """
        self.send_response(codigo)
        self.send_header("Content-Type", "application/xml")
        self.end_headers()
        # prettify() ja retorna bytes, així que no cal fer .encode()
        self.wfile.write(xml_bytes)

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
