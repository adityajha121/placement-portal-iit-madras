from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token
from models import db, User, StudentProfile, CompanyProfile

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register/student', methods=['POST'])
def register_student():
    data = request.get_json()
    
    if User.query.filter_by(email=data['email']).first():
        return jsonify({"message": "Email already exists"}), 400
        
    hashed_password = generate_password_hash(data['password'], method='pbkdf2:sha256')
    new_user = User(email=data['email'], password=hashed_password, role='student')
    
    db.session.add(new_user)
    db.session.commit() # Commit to get the user ID
    
    new_student = StudentProfile(
        user_id=new_user.id,
        name=data['name'],
        branch=data['branch'],
        cgpa=data['cgpa'],
        grad_year=data['grad_year']
    )
    
    db.session.add(new_student)
    db.session.commit()
    
    return jsonify({"message": "Student registered successfully!"}), 201

@auth_bp.route('/register/company', methods=['POST'])
def register_company():
    data = request.get_json()
    
    if User.query.filter_by(email=data['email']).first():
        return jsonify({"message": "Email already exists"}), 400
        
    hashed_password = generate_password_hash(data['password'], method='pbkdf2:sha256')
    new_user = User(email=data['email'], password=hashed_password, role='company')
    
    db.session.add(new_user)
    db.session.commit() # Commit to get the user ID
    
    new_company = CompanyProfile(
        user_id=new_user.id,
        company_name=data['company_name'],
        hr_contact=data['hr_contact'],
        website=data.get('website', '') # Optional field
    )
    
    db.session.add(new_company)
    db.session.commit()
    
    return jsonify({"message": "Company registered successfully! Pending Admin Approval."}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(email=data['email']).first()
    
    if not user or not check_password_hash(user.password, data['password']):
        return jsonify({"message": "Invalid email or password"}), 401
        
    if not user.is_active:
        return jsonify({"message": "Your account has been deactivated. Contact Admin."}), 403
        
    # Generating JWT token with user identity and role
    access_token = create_access_token(identity={'id': user.id, 'role': user.role})
    
    return jsonify({
        "message": "Login successful",
        "access_token": access_token,
        "role": user.role,
        "id": user.id  # ✅ YEH RAHI TERI MAIN FIX! Ab frontend ko ID mil jayegi.
    }), 200