from flask import Flask, jsonify, request

app = Flask(__name__)

libros = {
    101: {
        "id": 101, "titulo": "Clean Code", "autor": "Robert C. Martin", "disponible": True},
    102: {
        "id": 102, "titulo": "Python Crash C", "autor": "Erick Matthes", "disponible": True},
    103: {
        "id": 103, "titulo": "Architecture Patterns", "autor": "GoF", "disponible": True}
    }

@app.get("/")
def inicio():
    return jsonify(
        {
            "mensaje": "API REST de Biblioteca Universitaria",
            "versión": "1.0",
            "endpoints": [
                "GET /libros", # Muestra todos los libros
                "GET /libros/<id>", # Información de un libro
                "POST /libros", # Crear un libro
                "PUT /libros/<id>", # Modificar la disponibilidad
                "DELETE /libros/<id>" # Borrar un libro
            ]
        }
    )

if __name__ == "__main__":
    app.run(debug=True)

