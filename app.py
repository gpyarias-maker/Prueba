from flask import Flask, jsonify, request
import psycopg2

app = Flask(__name__)

conexion = psycopg2.connect(
    host="localhost",
    database="Inventario",
    user="postgres",
    password="12345",
    port="5432"
)

print("Conexión exitosa a PostgreSQL")

@app.route('/usuarios', methods=['GET'])
def obtener_usuarios():
    cursor = conexion.cursor()
    cursor.execute("SELECT id, nombre FROM usuarios")
    datos = cursor.fetchall()
    
    usuarios = []
    for usuario in datos:
        usuarios.append({
            "id": usuario[0],
            "nombre": usuario[1]
        })
    cursor.close()
    return jsonify(usuarios)


@app.route('/usuarios/<int:id>', methods=['GET'])
def obtener_usuario(id):
    cursor = conexion.cursor()
    cursor.execute("SELECT id, nombre FROM usuarios WHERE id=%s", (id,))
    usuario = cursor.fetchone()
    cursor.close()

    if usuario:
        return jsonify({
            "id": usuario[0],
            "nombre": usuario[1]
        })
    return jsonify({"error": "Usuario no encontrado"}), 404


@app.route('/usuarios', methods=['POST'])
def crear_usuario():
    datos = request.get_json()
    cursor = conexion.cursor()
    cursor.execute(
        'INSERT INTO usuarios(nombre) VALUES(%s) RETURNING id',
        (datos['nombre'],)
    )
    nuevo_id = cursor.fetchone()[0]
    conexion.commit()
    cursor.close()

    return jsonify({
        'id': nuevo_id,
        'nombre': datos['nombre']
    }), 201


@app.route('/usuarios/<int:id>', methods=['PUT'])
def actualizar_usuario(id):
    datos = request.get_json()
    cursor = conexion.cursor()
    cursor.execute(
        'UPDATE usuarios SET nombre=%s WHERE id=%s',
        (datos['nombre'], id)
    )
    conexion.commit()
    cursor.close()
    return jsonify({'mensaje': 'Usuario actualizado correctamente'})


@app.route('/usuarios/<int:id>', methods=['DELETE'])
def eliminar_usuario(id):
    cursor = conexion.cursor()
    cursor.execute('DELETE FROM usuarios WHERE id=%s', (id,))
    conexion.commit()
    cursor.close()
    return jsonify({'mensaje': 'Usuario eliminado correctamente'})


@app.route('/productos', methods=['GET'])
def obtener_productos():
    cursor = conexion.cursor()
    cursor.execute("SELECT id, nombre, precio, producto, activo FROM productos")
    datos = cursor.fetchall()
    
    productos = []
    for prod in datos:
        productos.append({
            "id": prod[0],
            "nombre": prod[1],
            "precio": float(prod[2]),  
            "producto": prod[3],
            "activo": prod[4]
        })
    cursor.close()
    return jsonify(productos)


@app.route('/productos/<int:id>', methods=['GET'])
def obtener_producto(id):
    cursor = conexion.cursor()
    cursor.execute("SELECT id, nombre, precio, producto, activo FROM productos WHERE id=%s", (id,))
    prod = cursor.fetchone()
    cursor.close()

    if prod:
        return jsonify({
            "id": prod[0],
            "nombre": prod[1],
            "precio": float(prod[2]),
            "producto": prod[3],
            "activo": prod[4]
        })
    return jsonify({"error": "Producto no encontrado"}), 404


@app.route('/productos', methods=['POST'])
def crear_producto():
    datos = request.get_json()
    cursor = conexion.cursor()
    
    cursor.execute(
        '''INSERT INTO productos (nombre, precio, producto, activo) 
           VALUES (%s, %s, %s, %s) RETURNING id''',
        (datos['nombre'], datos['precio'], datos.get('producto', ''), datos.get('activo', True))
    )
    nuevo_id = cursor.fetchone()[0]
    conexion.commit()
    cursor.close()

    return jsonify({
        'id': nuevo_id,
        'nombre': datos['nombre'],
        'precio': datos['precio'],
        'producto': datos.get('producto', ''),
        'activo': datos.get('activo', True)
    }), 201


@app.route('/productos/<int:id>', methods=['PUT'])
def actualizar_producto(id):
    datos = request.get_json()
    cursor = conexion.cursor()
    
    cursor.execute(
        '''UPDATE productos 
           SET nombre=%s, precio=%s, producto=%s, activo=%s 
           WHERE id=%s''',
        (datos['nombre'], datos['precio'], datos.get('producto', ''), datos.get('activo', True), id)
    )
    conexion.commit()
    cursor.close()
    return jsonify({'mensaje': 'Producto actualizado correctamente'})


@app.route('/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    cursor = conexion.cursor()
    cursor.execute('DELETE FROM productos WHERE id=%s', (id,))
    conexion.commit()
    cursor.close()
    return jsonify({'mensaje': 'Producto eliminado correctamente'})


if __name__ == '__main__':
    app.run(debug=True)