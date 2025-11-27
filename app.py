import os
import pymysql
from datetime import datetime
from flask import Flask, render_template, request, jsonify, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user

# Install PyMySQL as MySQLdb
pymysql.install_as_MySQLdb()

# Flask app configuration
app = Flask(__name__)
app.config['SECRET_KEY'] = 'tu_clave_secreta_muy_segura'

# MySQL Database Configuration
DB_USER = 'u760464709_22005150_usr'
DB_PASSWORD = 'qt|0DhR$7>H'
DB_HOST = '185.232.14.52'
DB_NAME = 'u760464709_22005150_bd'

app.config['SQLALCHEMY_DATABASE_URI'] = f'mysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
    'pool_pre_ping': True,
    'pool_recycle': 300,
}
# Update: Added DELETE and PUT endpoints for CRUD operations

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# --- Models ---
class User(UserMixin):
    def __init__(self, id):
        self.id = id

class HistorialConsultas(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.String(200))
    medicamento = db.Column(db.String(100))
    fechaHora = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'descripcion': self.descripcion,
            'medicamento': self.medicamento,
            'fechaHora': self.fechaHora.isoformat()
        }

# --- Setup DB ---
with app.app_context():
    db.create_all()

# --- Auth Loader ---
@login_manager.user_loader
def load_user(user_id):
    if user_id == 'pepe':
        return User(user_id)
    return None

# --- Routes ---

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == 'pepe' and password == 'pepe':
            user = User(username)
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            return render_template('login.html', error="Usuario o contraseña incorrectos")
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    print("Dashboard route accessed successfully")  # Debug
    return render_template('dashboard.html')

@app.route('/offline')
def offline():
    return render_template('offline.html') # Optional, or just serve dashboard

# --- API Routes for CRUD & Sync ---

@app.route('/api/consultas', methods=['GET'])
@login_required
def get_consultas():
    consultas = HistorialConsultas.query.order_by(HistorialConsultas.fechaHora.desc()).all()
    return jsonify([c.to_dict() for c in consultas])

@app.route('/api/consultas', methods=['POST'])
@login_required
def create_consulta():
    data = request.json
    new_consulta = HistorialConsultas(
        nombre=data.get('nombre'),
        descripcion=data.get('descripcion'),
        medicamento=data.get('medicamento'),
        fechaHora=datetime.fromisoformat(data.get('fechaHora')) if data.get('fechaHora') else datetime.utcnow()
    )
    db.session.add(new_consulta)
    db.session.commit()
    return jsonify(new_consulta.to_dict()), 201

@app.route('/api/sync', methods=['POST'])
@login_required
def sync_consultas():
    # Receive a list of consultations created offline
    data_list = request.json
    created_items = []
    for data in data_list:
        # Check if already exists or just add? 
        # For simplicity, we just add. In a real app, we might check UUIDs.
        new_consulta = HistorialConsultas(
            nombre=data.get('nombre'),
            descripcion=data.get('descripcion'),
            medicamento=data.get('medicamento'),
            fechaHora=datetime.fromisoformat(data.get('fechaHora')) if data.get('fechaHora') else datetime.utcnow()
        )
        db.session.add(new_consulta)
        created_items.append(new_consulta)
    
    db.session.commit()
    return jsonify([c.to_dict() for c in created_items]), 201

@app.route('/api/consultas/<int:id>', methods=['DELETE'])
@login_required
def delete_consulta(id):
    consulta = HistorialConsultas.query.get_or_404(id)
    db.session.delete(consulta)
    db.session.commit()
    return jsonify({'success': True, 'message': 'Consulta eliminada'}), 200

@app.route('/api/consultas/<int:id>', methods=['PUT'])
@login_required
def update_consulta(id):
    consulta = HistorialConsultas.query.get_or_404(id)
    data = request.json
    
    # Solo actualizar la fecha
    if 'fechaHora' in data:
        consulta.fechaHora = datetime.fromisoformat(data['fechaHora'])
        db.session.commit()
        return jsonify(consulta.to_dict()), 200
    else:
        return jsonify({'error': 'fechaHora es requerida'}), 400

@app.route('/sw.js')
def sw():
    return app.send_static_file('sw.js')

if __name__ == '__main__':
    app.run(debug=True)
