from flask import Flask, render_template, request, session

app = Flask(__name__)

app.config['SECRET_KEY'] = 'admin'


def condicion_aprobado(nota1, nota2, nota3, asistencia):
    notas = [nota1, nota2, nota3]
    promedio = sum(notas) / len(notas)

    if promedio >= 40 and asistencia >= 75:
        mensaje = f'Aprobado'
    elif promedio >= 40 and asistencia < 75:
        mensaje = f'Reprobado por tener una asistencia menor al 75%'
    else:
        mensaje = f'Reprobado'

    return mensaje, promedio


def condicion_nombres(nombre1, nombre2, nombre3):
    nombres = [nombre1, nombre2, nombre3]
    nombre_mayor = max(nombres, key=len)
    cantidad_letras = len(nombre_mayor)
    return f'El nombre con mayor cantidad de caracteres es: {nombre_mayor}', (f'El nombre tiene: {cantidad_letras} '
                                                                              f'caracteres')


# Página inicial
@app.route('/')
def index():
    return render_template('index.html')


# Ejercicio 1
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    mensaje = None
    promedio = None
    if request.method == 'POST':
        session['nota1'] = int(request.form['nota1'])
        session['nota2'] = int(request.form['nota2'])
        session['nota3'] = int(request.form['nota3'])
        session['asistencia'] = int(request.form['asistencia'])

        mensaje, promedio = condicion_aprobado(session['nota1'], session['nota2'], session['nota3'], session['asistencia']
                                           )

    return render_template('ejercicio1.html', mensaje=mensaje, promedio=promedio)


# Ejercicio 2
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    nombre1 = None
    nombre2 = None
    nombre3 = None
    nombre_mayor = None
    cantidad_letras = None
    if request.method == 'POST':
        session['nombre1'] = request.form['nombre1']
        session['nombre2'] = request.form['nombre2']
        session['nombre3'] = request.form['nombre3']

        nombre_mayor, cantidad_letras = condicion_nombres(session['nombre1'], session['nombre2'], session['nombre3'])
    return render_template('ejercicio2.html', nombre_mayor=nombre_mayor,
                           cantidad_letras=cantidad_letras)


if __name__ == '__main__':
    app.run(debug=True)
