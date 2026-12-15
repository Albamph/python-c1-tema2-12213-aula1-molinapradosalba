"""
Enunciado:
Desarrolla una API REST utilizando Flask que permita realizar operaciones básicas sobre una lista de tareas (to-do list).
La API debe exponer los siguientes endpoints:

1. `GET /tasks`: Devuelve la lista completa de tareas.
2. `POST /tasks`: Agrega una nueva tarea. El cuerpo de la solicitud debe incluir un JSON con el campo "name".
3. `DELETE /tasks/<task_id>`: Elimina una tarea específica por su ID.
4. `PUT /tasks/<task_id>`: Actualiza el nombre de una tarea existente por su ID. El cuerpo de la solicitud debe incluir un JSON con el campo "name".

Observa que el mismo endpoint (por ejemplo, `/tasks/<task_id>`) puede recibir diferentes verbos HTTP (DELETE, PUT) y realizar distintas operaciones según el verbo utilizado. Esta es una característica fundamental de las APIs REST.

Requisitos:
- Cada tarea debe tener un ID único (entero) y un nombre (cadena de texto).
- La lista de tareas debe almacenarse en memoria (no es necesario usar una base de datos).
- Maneja errores como intentar eliminar o actualizar una tarea que no existe.

Ejemplo:
Si la lista de tareas inicial está vacía:
1. Una solicitud `POST /tasks` con el cuerpo `{"name": "Comprar leche"}` debe agregar la tarea con ID 1.
2. Una solicitud `GET /tasks` debe devolver `[{"id": 1, "name": "Comprar leche"}]`.
3. Una solicitud `PUT /tasks/1` con el cuerpo `{"name": "Comprar pan"}` debe actualizar la tarea con ID 1.
4. Una solicitud `GET /tasks` debe devolver `[{"id": 1, "name": "Comprar pan"}]`.
5. Una solicitud `DELETE /tasks/1` debe eliminar la tarea con ID 1.
6. Una solicitud `GET /tasks` debe devolver `[]`.

Tu tarea es implementar esta API en Flask.
"""

from flask import Flask, jsonify, request

# Esta lista almacenará todas las tareas
tasks = []
# Este contador se usará para asignar IDs únicos
next_id = 1

def create_app():
    """
    Crea y configura la aplicación Flask
    """
    global tasks, next_id

    # Cada vegada que creem l'aplicació, comencem amb la llista buida
    tasks.clear()
    next_id = 1

    app = Flask(__name__)

    @app.route('/tasks', methods=['GET'])
    def get_tasks():
        """
        Devuelve la lista completa de tareas
        """
        # Retornem totes les tasques (pot ser una llista buida)
        return jsonify(tasks), 200

    @app.route('/tasks', methods=['POST'])
    def add_task():
        """
        Agrega una nueva tarea
        El cuerpo de la solicitud debe incluir un JSON con el campo "name"
        """
        global next_id

        datos = request.get_json(silent=True)

        # Validem que hi hagi dades i que tinguin el camp "name"
        if not datos or "name" not in datos:
            return jsonify({"error": "El campo 'name' es obligatorio"}), 400

        # Creem la tasca nova amb el següent ID disponible
        nueva_tarea = {"id": next_id, "name": datos["name"]}
        tasks.append(nueva_tarea)
        next_id += 1

        # 201 Created: s'ha creat un recurs nou
        return jsonify(nueva_tarea), 201

    @app.route('/tasks/<int:task_id>', methods=['DELETE'])
    def delete_task(task_id):
        """
        Elimina una tarea específica por su ID
        """
        tarea = next((t for t in tasks if t["id"] == task_id), None)

        if tarea is None:
            return jsonify({"error": "Task not found"}), 404

        # Traiem la tasca de la llista
        tasks.remove(tarea)
        return jsonify({"message": "Task deleted"}), 200

    @app.route('/tasks/<int:task_id>', methods=['PUT'])
    def update_task(task_id):
        """
        Actualiza el nombre de una tarea existente por su ID
        El cuerpo de la solicitud debe incluir un JSON con el campo "name"
        Código de estado: 200 - OK si se actualizó, 404 - Not Found si no existe
        """
        tarea = next((t for t in tasks if t["id"] == task_id), None)

        if tarea is None:
            return jsonify({"error": "Task not found"}), 404

        datos = request.get_json(silent=True)
        if not datos or "name" not in datos:
            return jsonify({"error": "El campo 'name' es obligatorio"}), 400

        # Canviem el nom de la tasca (es modifica directament dins de la llista)
        tarea["name"] = datos["name"]
        return jsonify(tarea), 200

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
