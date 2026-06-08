from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

#conexion con la base de datos
def conexion_bd():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="crud_equipos"
    )

# READ

@app.route('/')
def index():
    db = conexion_bd()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM equipo")
    equipos = cursor.fetchall()
    db.close()
    return render_template('index.html', equipos=equipos)

#crear mostrar formulario

@app.route('/crear', methods=['GET'])
def crear():
    return render_template('crear.html')

#crear logica  guardar en la bd

@app.route('/crear', methods=['POST'])
def guardar():

    descripcion = request.form['descripcion']
    costo = int(request.form['costo']) * 10

    db = conexion_bd()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO equipo( descripcion, costo) VALUES(%s, %s)",
        (descripcion, costo)
    )
    db.commit()
    db.close()
    return redirect(url_for('index'))


# editar mostrar formulario
@app.route('/editar/<int:id>', methods=['GET'])
def editar(id):
    db = conexion_bd()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM equipo WHERE id = %s", (id,))
    equipo = cursor.fetchone()
    db.close()
    return render_template('editar.html', equipo=equipo)

# editar actualizar en la base de datos
@app.route('/editar/<int:id>', methods=['POST'])
def actualizar(id):
    descripcion = request.form['descripcion']
    costo = int(request.form['costo']) * 10
    
    db = conexion_bd()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE equipo SET descripcion = %s, costo = %s WHERE id = %s",
        (descripcion, costo, id)
    )
    db.commit()
    db.close()
    return redirect(url_for('index'))

# eliminar
@app.route('/eliminar/<int:id>')
def eliminar(id):
    db = conexion_bd()
    cursor = db.cursor()
    cursor.execute("DELETE FROM equipo WHERE id = %s", (id,))
    db.commit()
    db.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)