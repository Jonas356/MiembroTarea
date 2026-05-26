# librerias a usar en el modulo
from flask import request, render_template, redirect, url_for, Blueprint

# Referencia a la base de datos 
from blueprintapp.app import db
# Modelos con los que interactua el modulo
from blueprintapp.miembros.models import Miembro

bp_miembros = Blueprint('bp_miembro', __name__,template_folder='templates')

@bp_miembros.route('/miembros')
def index():
    miembros = Miembro.query.all()
    return render_template('miembros/index.html', miembros=miembros)

@bp_miembros.route("/create", methods=['GET','POST'])
def create():
    if request.method == 'GET':
        return render_template('miembros/create.html')
    elif request.method == 'POST':
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        #Crear un objeto miembro
        miembro = Miembro(nombre=nombre, email=email)
        # insertar en la base de datos a atraves del ORM
        db.session.add(miembro)
        db.session.commit()
        # redireccion al listado de miembros
        return redirect(url_for('bp_miembro.index'))
    
@bp_miembros.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    miembro = Miembro.query.get_or_404(id)
    if request.method == 'POST':
        miembro.nombre = request.form.get('nombre')
        miembro.email = request.form.get('email')
        db.session.commit()
        return redirect(url_for('bp_miembro.index'))
    return render_template('miembros/edit.html', miembro=miembro)

@bp_miembros.route('/delete/<int:id>', methods=['POST', 'GET'])
def delete(id):
    miembro = Miembro.query.get_or_404(id)
    db.session.delete(miembro)
    db.session.commit()
    return redirect(url_for('bp_miembro.index'))