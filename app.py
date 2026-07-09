# Laboratorio S08
import sys
try:
    from flask import Flask
except ImportError:
    sys.stderr.write("Error: Flask no está instalado. Instale con 'pip install flask'\n")
    sys.exit(1)

app = Flask(__name__)


@app.route('/')
def inicio():
    return '<h1>Cambio del título de la página principal</h1><p>Laboratorio S07b - Programación IV</p>'


@app.route('/acerca')
def acerca():
    return '<h1>Acerca del estudiante</h1><p>Nombre: Catalina Artavia.</p>' \
    '<p> Espero hacer una web interactiva y con base de datos.</p>'

@app.route('/contacto')
def contacto():
    return '<h1>Contacto</h1><p>Correo institucional: catalina.artavia@example.com</p>'

    


if __name__ == '__main__':
    app.run(debug=True)