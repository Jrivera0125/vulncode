from flask import Flask, request, render_template_string, session, redirect
import sqlite3
import subprocess
import pickle
import base64

app = Flask(__name__)
app.secret_key = 'clave_secreta_insegura'  # Secreto débil

# SQL Injection vulnerable
@app.route('/buscar')
def buscar():
    conn = sqlite3.connect('usuarios.db')
    cursor = conn.cursor()
    
    # VULNERABLE: SQL Injection directa
    usuario = request.args.get('usuario', '')
    query = f"SELECT * FROM usuarios WHERE nombre = '{usuario}'"
    
    cursor.execute(query)
    resultados = cursor.fetchall()
    return str(resultados)

# Command Injection vulnerable
@app.route('/ping')
def ping():
    # VULNERABLE: Command Injection
    ip = request.args.get('ip', '127.0.0.1')
    resultado = subprocess.check_output(f'ping -c 1 {ip}', shell=True)
    return resultado

# XSS vulnerable
@app.route('/comentario')
def comentario():
    # VULNERABLE: XSS
    coment = request.args.get('texto', '')
    html = f"<div>Comentario: {coment}</div>"
    return render_template_string(html)

# Path Traversal vulnerable
@app.route('/archivo')
def leer_archivo():
    # VULNERABLE: Path Traversal
    nombre = request.args.get('nombre', '')
    with open(f"archivos/{nombre}", 'r') as f:
        return f.read()

# Insecure Deserialization
@app.route('/datos')
def datos():
    # VULNERABLE: Insecure Deserialization
    data = request.args.get('data', '')
    decoded = base64.b64decode(data)
    obj = pickle.loads(decoded)  # Peligroso!
    return "Datos procesados"

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)
