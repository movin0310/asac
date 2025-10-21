from flask import Flask, request, jsonify, send_from_directory, send_file
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from datetime import datetime
import os
from dotenv import load_dotenv
from pdf_generator import (
    create_baptism_certificate, 
    create_death_certificate,
    create_monthly_baptism_report,
    create_parish_annual_report,
    create_family_report
)
import io

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SESSION_SECRET', 'dev-secret-key-change-in-production')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024

CORS(app, supports_credentials=True, origins=['http://localhost:5000', 'http://0.0.0.0:5000'])

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)

ALLOWED_EXTENSIONS = {'pdf', 'jpg', 'jpeg', 'png'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

DIOCESES = [
    'Chingleput', 'Coimbatore', 'Dharmapuri', 'Dindigul', 'Kottar',
    'Kumbakonam', 'Kuzhithurai', 'Madras - Mylapore', 'Madurai',
    'Ootacamund', 'Palayamkottai', 'Pondicherry - Cuddalore',
    'Salem', 'Sivagangai', 'Thanjavur', 'Tiruchirapalli', 'Tuticorin', 'Vellore'
]

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class BaptismRecord(db.Model):
    __tablename__ = 'baptism_records'
    id = db.Column(db.Integer, primary_key=True)
    child_name = db.Column(db.String(200), nullable=False)
    child_name_tamil = db.Column(db.String(200))
    date_of_birth = db.Column(db.Date, nullable=False)
    baptism_date = db.Column(db.Date, nullable=False)
    father_name = db.Column(db.String(200), nullable=False)
    father_name_tamil = db.Column(db.String(200))
    mother_name = db.Column(db.String(200), nullable=False)
    mother_name_tamil = db.Column(db.String(200))
    street_address = db.Column(db.String(300), nullable=False)
    street_address_tamil = db.Column(db.String(300))
    parish = db.Column(db.String(200), nullable=False)
    parish_tamil = db.Column(db.String(200))
    village_name = db.Column(db.String(200), nullable=False)
    village_name_tamil = db.Column(db.String(200))
    diocese = db.Column(db.String(100), nullable=False)
    priest_name = db.Column(db.String(200), nullable=False)
    priest_name_tamil = db.Column(db.String(200))
    godfather = db.Column(db.String(200))
    godfather_tamil = db.Column(db.String(200))
    godmother = db.Column(db.String(200))
    godmother_tamil = db.Column(db.String(200))
    phone_number = db.Column(db.String(20))
    email = db.Column(db.String(100))
    anbiam_name = db.Column(db.String(200))
    anbiam_name_tamil = db.Column(db.String(200))
    family_name = db.Column(db.String(200))
    family_name_tamil = db.Column(db.String(200))
    birth_place = db.Column(db.String(200))
    birth_place_tamil = db.Column(db.String(200))
    birth_certificate_path = db.Column(db.String(500))
    family_card_number = db.Column(db.String(50))
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class DeathRecord(db.Model):
    __tablename__ = 'death_records'
    id = db.Column(db.Integer, primary_key=True)
    deceased_name = db.Column(db.String(200), nullable=False)
    deceased_name_tamil = db.Column(db.String(200))
    death_date = db.Column(db.Date, nullable=False)
    father_name = db.Column(db.String(200))
    father_name_tamil = db.Column(db.String(200))
    mother_name = db.Column(db.String(200))
    mother_name_tamil = db.Column(db.String(200))
    street_address = db.Column(db.String(300), nullable=False)
    street_address_tamil = db.Column(db.String(300))
    parish = db.Column(db.String(200), nullable=False)
    parish_tamil = db.Column(db.String(200))
    village_name = db.Column(db.String(200), nullable=False)
    village_name_tamil = db.Column(db.String(200))
    diocese = db.Column(db.String(100), nullable=False)
    priest_name = db.Column(db.String(200), nullable=False)
    priest_name_tamil = db.Column(db.String(200))
    phone_number = db.Column(db.String(20))
    email = db.Column(db.String(100))
    anbiam_name = db.Column(db.String(200))
    anbiam_name_tamil = db.Column(db.String(200))
    family_name = db.Column(db.String(200))
    family_name_tamil = db.Column(db.String(200))
    family_card_number = db.Column(db.String(50))
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(username=data.get('username')).first()
    
    if user and user.check_password(data.get('password')):
        login_user(user)
        return jsonify({
            'success': True,
            'user': {
                'id': user.id,
                'username': user.username,
                'role': user.role
            }
        })
    
    return jsonify({'success': False, 'message': 'Invalid credentials'}), 401

@app.route('/api/auth/logout', methods=['POST'])
@login_required
def logout():
    logout_user()
    return jsonify({'success': True})

@app.route('/api/auth/me', methods=['GET'])
@login_required
def get_current_user():
    return jsonify({
        'id': current_user.id,
        'username': current_user.username,
        'role': current_user.role
    })

@app.route('/api/dioceses', methods=['GET'])
@login_required
def get_dioceses():
    return jsonify(DIOCESES)

@app.route('/uploads/<path:filename>')
@login_required
def serve_upload(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/api/baptism', methods=['GET', 'POST'])
@login_required
def baptism_records():
    if request.method == 'POST':
        if current_user.role not in ['admin', 'data_entry']:
            return jsonify({'error': 'Unauthorized'}), 403
        
        data = request.form
        file = request.files.get('birth_certificate')
        
        file_path = None
        if file and allowed_file(file.filename):
            filename = secure_filename(f"{datetime.utcnow().timestamp()}_{file.filename}")
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)
            file_path = filename
        
        record = BaptismRecord(
            child_name=data.get('child_name'),
            child_name_tamil=data.get('child_name_tamil'),
            date_of_birth=datetime.strptime(data.get('date_of_birth'), '%Y-%m-%d').date(),
            baptism_date=datetime.strptime(data.get('baptism_date'), '%Y-%m-%d').date(),
            father_name=data.get('father_name'),
            father_name_tamil=data.get('father_name_tamil'),
            mother_name=data.get('mother_name'),
            mother_name_tamil=data.get('mother_name_tamil'),
            street_address=data.get('street_address'),
            street_address_tamil=data.get('street_address_tamil'),
            parish=data.get('parish'),
            parish_tamil=data.get('parish_tamil'),
            village_name=data.get('village_name'),
            village_name_tamil=data.get('village_name_tamil'),
            diocese=data.get('diocese'),
            priest_name=data.get('priest_name'),
            priest_name_tamil=data.get('priest_name_tamil'),
            godfather=data.get('godfather'),
            godfather_tamil=data.get('godfather_tamil'),
            godmother=data.get('godmother'),
            godmother_tamil=data.get('godmother_tamil'),
            phone_number=data.get('phone_number'),
            email=data.get('email'),
            anbiam_name=data.get('anbiam_name'),
            anbiam_name_tamil=data.get('anbiam_name_tamil'),
            family_name=data.get('family_name'),
            family_name_tamil=data.get('family_name_tamil'),
            birth_place=data.get('birth_place'),
            birth_place_tamil=data.get('birth_place_tamil'),
            birth_certificate_path=file_path,
            family_card_number=data.get('family_card_number'),
            created_by=current_user.id
        )
        
        db.session.add(record)
        db.session.commit()
        
        return jsonify({'success': True, 'id': record.id})
    
    else:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        search = request.args.get('search', '')
        
        query = BaptismRecord.query
        
        if search:
            search_filter = db.or_(
                BaptismRecord.child_name.ilike(f'%{search}%'),
                BaptismRecord.father_name.ilike(f'%{search}%'),
                BaptismRecord.mother_name.ilike(f'%{search}%'),
                BaptismRecord.family_name.ilike(f'%{search}%'),
                BaptismRecord.anbiam_name.ilike(f'%{search}%')
            )
            query = query.filter(search_filter)
        
        pagination = query.order_by(BaptismRecord.created_at.desc()).paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        records = [{
            'id': r.id,
            'child_name': r.child_name,
            'child_name_tamil': r.child_name_tamil,
            'date_of_birth': r.date_of_birth.isoformat(),
            'baptism_date': r.baptism_date.isoformat(),
            'father_name': r.father_name,
            'mother_name': r.mother_name,
            'parish': r.parish,
            'diocese': r.diocese,
            'created_at': r.created_at.isoformat()
        } for r in pagination.items]
        
        return jsonify({
            'records': records,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        })

@app.route('/api/baptism/<int:id>', methods=['GET', 'PUT', 'DELETE'])
@login_required
def baptism_record(id):
    record = BaptismRecord.query.get_or_404(id)
    
    if request.method == 'GET':
        return jsonify({
            'id': record.id,
            'child_name': record.child_name,
            'child_name_tamil': record.child_name_tamil,
            'date_of_birth': record.date_of_birth.isoformat(),
            'baptism_date': record.baptism_date.isoformat(),
            'father_name': record.father_name,
            'father_name_tamil': record.father_name_tamil,
            'mother_name': record.mother_name,
            'mother_name_tamil': record.mother_name_tamil,
            'street_address': record.street_address,
            'street_address_tamil': record.street_address_tamil,
            'parish': record.parish,
            'parish_tamil': record.parish_tamil,
            'village_name': record.village_name,
            'village_name_tamil': record.village_name_tamil,
            'diocese': record.diocese,
            'priest_name': record.priest_name,
            'priest_name_tamil': record.priest_name_tamil,
            'godfather': record.godfather,
            'godfather_tamil': record.godfather_tamil,
            'godmother': record.godmother,
            'godmother_tamil': record.godmother_tamil,
            'phone_number': record.phone_number,
            'email': record.email,
            'anbiam_name': record.anbiam_name,
            'anbiam_name_tamil': record.anbiam_name_tamil,
            'family_name': record.family_name,
            'family_name_tamil': record.family_name_tamil,
            'birth_place': record.birth_place,
            'birth_place_tamil': record.birth_place_tamil,
            'birth_certificate_path': record.birth_certificate_path,
            'family_card_number': record.family_card_number
        })
    
    elif request.method == 'DELETE':
        if current_user.role != 'admin':
            return jsonify({'error': 'Only admins can delete records'}), 403
        
        db.session.delete(record)
        db.session.commit()
        return jsonify({'success': True})

@app.route('/api/death', methods=['GET', 'POST'])
@login_required
def death_records():
    if request.method == 'POST':
        if current_user.role not in ['admin', 'data_entry']:
            return jsonify({'error': 'Unauthorized'}), 403
        
        data = request.get_json()
        
        record = DeathRecord(
            deceased_name=data.get('deceased_name'),
            deceased_name_tamil=data.get('deceased_name_tamil'),
            death_date=datetime.strptime(data.get('death_date'), '%Y-%m-%d').date(),
            father_name=data.get('father_name'),
            father_name_tamil=data.get('father_name_tamil'),
            mother_name=data.get('mother_name'),
            mother_name_tamil=data.get('mother_name_tamil'),
            street_address=data.get('street_address'),
            street_address_tamil=data.get('street_address_tamil'),
            parish=data.get('parish'),
            parish_tamil=data.get('parish_tamil'),
            village_name=data.get('village_name'),
            village_name_tamil=data.get('village_name_tamil'),
            diocese=data.get('diocese'),
            priest_name=data.get('priest_name'),
            priest_name_tamil=data.get('priest_name_tamil'),
            phone_number=data.get('phone_number'),
            email=data.get('email'),
            anbiam_name=data.get('anbiam_name'),
            anbiam_name_tamil=data.get('anbiam_name_tamil'),
            family_name=data.get('family_name'),
            family_name_tamil=data.get('family_name_tamil'),
            family_card_number=data.get('family_card_number'),
            created_by=current_user.id
        )
        
        db.session.add(record)
        db.session.commit()
        
        return jsonify({'success': True, 'id': record.id})
    
    else:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        search = request.args.get('search', '')
        
        query = DeathRecord.query
        
        if search:
            search_filter = db.or_(
                DeathRecord.deceased_name.ilike(f'%{search}%'),
                DeathRecord.father_name.ilike(f'%{search}%'),
                DeathRecord.mother_name.ilike(f'%{search}%'),
                DeathRecord.family_name.ilike(f'%{search}%'),
                DeathRecord.anbiam_name.ilike(f'%{search}%')
            )
            query = query.filter(search_filter)
        
        pagination = query.order_by(DeathRecord.created_at.desc()).paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        records = [{
            'id': r.id,
            'deceased_name': r.deceased_name,
            'deceased_name_tamil': r.deceased_name_tamil,
            'death_date': r.death_date.isoformat(),
            'father_name': r.father_name,
            'mother_name': r.mother_name,
            'parish': r.parish,
            'diocese': r.diocese,
            'created_at': r.created_at.isoformat()
        } for r in pagination.items]
        
        return jsonify({
            'records': records,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        })

@app.route('/api/death/<int:id>', methods=['GET', 'DELETE'])
@login_required
def death_record(id):
    record = DeathRecord.query.get_or_404(id)
    
    if request.method == 'GET':
        return jsonify({
            'id': record.id,
            'deceased_name': record.deceased_name,
            'deceased_name_tamil': record.deceased_name_tamil,
            'death_date': record.death_date.isoformat(),
            'father_name': record.father_name,
            'father_name_tamil': record.father_name_tamil,
            'mother_name': record.mother_name,
            'mother_name_tamil': record.mother_name_tamil,
            'street_address': record.street_address,
            'street_address_tamil': record.street_address_tamil,
            'parish': record.parish,
            'parish_tamil': record.parish_tamil,
            'village_name': record.village_name,
            'village_name_tamil': record.village_name_tamil,
            'diocese': record.diocese,
            'priest_name': record.priest_name,
            'priest_name_tamil': record.priest_name_tamil,
            'phone_number': record.phone_number,
            'email': record.email,
            'anbiam_name': record.anbiam_name,
            'anbiam_name_tamil': record.anbiam_name_tamil,
            'family_name': record.family_name,
            'family_name_tamil': record.family_name_tamil,
            'family_card_number': record.family_card_number
        })
    
    elif request.method == 'DELETE':
        if current_user.role != 'admin':
            return jsonify({'error': 'Only admins can delete records'}), 403
        
        db.session.delete(record)
        db.session.commit()
        return jsonify({'success': True})

@app.route('/api/baptism/<int:id>/certificate', methods=['GET'])
@login_required
def baptism_certificate(id):
    record = BaptismRecord.query.get_or_404(id)
    pdf = create_baptism_certificate(record)
    
    return send_file(
        io.BytesIO(pdf),
        mimetype='application/pdf',
        as_attachment=True,
        download_name=f'baptism_certificate_{id}.pdf'
    )

@app.route('/api/death/<int:id>/certificate', methods=['GET'])
@login_required
def death_certificate(id):
    record = DeathRecord.query.get_or_404(id)
    pdf = create_death_certificate(record)
    
    return send_file(
        io.BytesIO(pdf),
        mimetype='application/pdf',
        as_attachment=True,
        download_name=f'death_certificate_{id}.pdf'
    )

@app.route('/api/reports/monthly-baptism', methods=['GET'])
@login_required
def monthly_baptism_report():
    month = request.args.get('month', type=int)
    year = request.args.get('year', type=int)
    
    if not month or not year:
        return jsonify({'error': 'Month and year are required'}), 400
    
    records = BaptismRecord.query.filter(
        db.extract('month', BaptismRecord.baptism_date) == month,
        db.extract('year', BaptismRecord.baptism_date) == year
    ).all()
    
    pdf = create_monthly_baptism_report(month, year, records)
    
    return send_file(
        io.BytesIO(pdf),
        mimetype='application/pdf',
        as_attachment=True,
        download_name=f'monthly_baptism_{month}_{year}.pdf'
    )

@app.route('/api/reports/annual-parish', methods=['GET'])
@login_required
def annual_parish_report():
    parish = request.args.get('parish')
    year = request.args.get('year', type=int)
    
    if not parish or not year:
        return jsonify({'error': 'Parish and year are required'}), 400
    
    baptism_count = BaptismRecord.query.filter(
        BaptismRecord.parish.ilike(f'%{parish}%'),
        db.extract('year', BaptismRecord.baptism_date) == year
    ).count()
    
    death_count = DeathRecord.query.filter(
        DeathRecord.parish.ilike(f'%{parish}%'),
        db.extract('year', DeathRecord.death_date) == year
    ).count()
    
    pdf = create_parish_annual_report(parish, year, baptism_count, death_count)
    
    return send_file(
        io.BytesIO(pdf),
        mimetype='application/pdf',
        as_attachment=True,
        download_name=f'parish_report_{parish}_{year}.pdf'
    )

@app.route('/api/reports/family', methods=['GET'])
@login_required
def family_report():
    family_name = request.args.get('family_name')
    
    if not family_name:
        return jsonify({'error': 'Family name is required'}), 400
    
    baptism_records = BaptismRecord.query.filter(
        BaptismRecord.family_name.ilike(f'%{family_name}%')
    ).all()
    
    death_records = DeathRecord.query.filter(
        DeathRecord.family_name.ilike(f'%{family_name}%')
    ).all()
    
    pdf = create_family_report(family_name, baptism_records, death_records)
    
    return send_file(
        io.BytesIO(pdf),
        mimetype='application/pdf',
        as_attachment=True,
        download_name=f'family_report_{family_name}.pdf'
    )

@app.route('/api/init', methods=['POST'])
def initialize_database():
    db.create_all()
    
    admin = User.query.filter_by(username='admin').first()
    if not admin:
        admin = User(username='admin', role='admin')
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
    
    return jsonify({'success': True, 'message': 'Database initialized'})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            admin = User(username='admin', role='admin')
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            print("Created default admin user: admin/admin123")
    
    app.run(host='0.0.0.0', port=8000, debug=True)
