"""
Enunciado:
Desarrolla una API REST utilizando Flask que gestione un catálogo de animales e implemente
manejo de errores personalizado con el decorador @app.errorhandler.

La API debe exponer los siguientes endpoints:

1. `GET /animals`: Devuelve la lista completa de animales.
2. `GET /animals/<animal_id>`: Devuelve la información de un animal específico por su ID.
3. `POST /animals`: Agrega un nuevo animal. El cuerpo debe incluir JSON con campos "name" y "species".
4. `DELETE /animals/<animal_id>`: Elimina un animal específico por su ID.

Además, debes implementar manejadores personalizados para los siguientes errores HTTP:

- 400 (Bad Request): Cuando faltan datos necesarios o tienen formato incorrecto.
- 404 (Not Found): Cuando se solicita un animal que no existe.
- 405 (Method Not Allowed): Cuando se utiliza un método HTTP no permitido.
- 500 (Internal Server Error): Para errores internos del servidor.

Requisitos:
- Implementar los manejadores de errores utilizando el decorador @app.errorhandler.
- Cada manejador debe devolver una respuesta JSON con un mensaje descriptivo y el código de estado correspondiente.
- Asegúrate de que la función delete_animal lance un error 404 cuando se intenta eliminar un animal que no existe.
- Implementa un manejador para el error 500 que registre el error en los logs de la aplicación.

Ejemplo:
- Una solicitud a un endpoint inexistente debe activar el manejador de error 404.
- Una solicitud POST sin los campos requeridos debe activar el manejador de error 400.
- Intentar eliminar un animal inexistente debe activar el manejador de error 404.

Tu tarea es implementar esta API en Flask con el manejo adecuado de errores.
"""

from flask import Flask, jsonify, request, abort
import logging

# Configuración del registro (logging)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Lista de animales predefinida
animals = [
    {"id": 1, "name": "León", "species": "Panthera leo"},
    {"id": 2, "name": "Elefante", "species": "Loxodonta africana"},
    {"id": 3, "name": "Jirafa", "species": "Giraffa camelopardalis"}
]

# Este contador se usará para asignar IDs únicos
next_id = 4

# Còpia de la llista inicial, per poder-la restaurar
ANIMALES_INICIALES = [dict(animal) for animal in animals]

def create_app():
    """
    Crea y configura la aplicación Flask con manejadores de errores personalizados
    """
    global next_id

    # Cada vegada que creem l'aplicació, tornem a la llista inicial
    animals.clear()
    animals.extend(dict(animal) for animal in ANIMALES_INICIALES)
    next_id = 4

    app = Flask(__name__)

    # Manejador de errores 400 - Bad Request
    @app.errorhandler(400)
    def bad_request(error):
        """
        Maneja errores de solicitud incorrecta (400)
        Devuelve un JSON con mensaje de error y código de estado 400
        """
        app.logger.warning(f"Solicitud incorrecta en {request.path}: {error.description}")
        return jsonify({"error": "Bad Request", "message": "Faltan datos o tienen un formato incorrecto"}), 400

    # Manejador de errores 404 - Not Found
    @app.errorhandler(404)
    def not_found(error):
        """
        Maneja errores de recurso no encontrado (404)
        Devuelve un JSON con mensaje de error y código de estado 404
        """
        app.logger.info(f"Recurso no encontrado: {request.path}")
        return jsonify({"error": "Not Found", "message": "El recurso solicitado no existe"}), 404

    # Manejador de errores 405 - Method Not Allowed
    @app.errorhandler(405)
    def method_not_allowed(error):
        """
        Maneja errores de método no permitido (405)
        Devuelve un JSON con mensaje de error y código de estado 405
        """
        app.logger.warning(f"Método {request.method} no permitido en {request.path}")
        return jsonify({"error": "Method Not Allowed", "message": f"El método {request.method} no está permitido en esta ruta"}), 405

    # Manejador de errores 500 - Internal Server Error
    @app.errorhandler(500)
    def internal_error(error):
        """
        Maneja errores internos del servidor (500)
        Registra el error en los logs y devuelve un JSON con mensaje de error
        """
        app.logger.error(f"Error interno en la ruta {request.path}: {error}")
        return jsonify({"error": "Internal Server Error", "message": "Se ha producido un error interno en el servidor"}), 500

    @app.route('/animals', methods=['GET'])
    def get_animals():
        """
        Devuelve la lista completa de animales
        """
        return jsonify(animals), 200

    @app.route('/animals/<int:animal_id>', methods=['GET'])
    def get_animal(animal_id):
        """
        Devuelve la información de un animal específico por su ID
        Si el animal no existe, debe activar un error 404
        """
        animal = next((a for a in animals if a["id"] == animal_id), None)
        if animal is None:
            abort(404)
        return jsonify(animal), 200

    @app.route('/animals', methods=['POST'])
    def add_animal():
        """
        Agrega un nuevo animal
        El cuerpo debe incluir JSON con campos "name" y "species"
        Si falta algún campo, debe activar un error 400
        """
        global next_id

        datos = request.get_json(silent=True)
        if not datos or "name" not in datos or "species" not in datos:
            abort(400)

        nuevo_animal = {"id": next_id, "name": datos["name"], "species": datos["species"]}
        animals.append(nuevo_animal)
        next_id += 1

        return jsonify(nuevo_animal), 201

    @app.route('/animals/<int:animal_id>', methods=['DELETE'])
    def delete_animal(animal_id):
        """
        Elimina un animal específico por su ID
        Si el animal no existe, debe activar un error 404
        """
        animal = next((a for a in animals if a["id"] == animal_id), None)
        if animal is None:
            abort(404)

        animals.remove(animal)
        # 204 No Content: eliminat correctament, sense res a retornar
        return "", 204

    # Endpoint adicional que lanza un error 500 para probar el manejador
    @app.route('/test-error', methods=['GET'])
    def test_error():
        """
        Endpoint de prueba que lanza un error 500 intencionalmente
        """
        raise Exception("Error de prueba intencionado")

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
