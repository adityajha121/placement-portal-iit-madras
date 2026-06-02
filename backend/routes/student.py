from flask import Blueprint, jsonify, request
from models import db, StudentProfile, PlacementDrive, Application, ChatMessage, Interview
from datetime import datetime
import os
from werkzeug.utils import secure_filename

student_bp = Blueprint('student', __name__)

# --- UPDATED HELPER (Crucial Fix) ---
# Frontend se 'user_id' aa raha hai, toh filter_by(user_id=...) karna hai
def get_student_profile_by_user(user_id):
    return StudentProfile.query.filter_by(user_id=user_id).first()

# 1. Student Dashboard (View Approved & Eligible Drives)
@student_bp.route('/drives/<int:user_id>', methods=['GET'])
def get_drives(user_id):
    student = get_student_profile_by_user(user_id)
    if not student:
        return jsonify({"message": "Student profile not found"}), 404

    only_eligible = request.args.get('eligible', 'false').lower() == 'true'
    
    drives = PlacementDrive.query.filter_by(status='Approved').all()
    result = []
    
    for drive in drives:
        # Simple eligibility check
        is_eligible = (
            student.cgpa >= drive.eligibility_cgpa and
            student.grad_year == drive.eligibility_year and
            (drive.eligibility_branch.lower() == 'any' or drive.eligibility_branch.lower() in student.branch.lower())
        )
        
        if only_eligible and not is_eligible:
            continue
            
        result.append({
            "id": drive.id,
            "company_name": drive.company.company_name,
            "job_title": drive.job_title,
            "description": drive.job_description,
            "deadline": drive.application_deadline.strftime("%Y-%m-%d"),
            "is_eligible": is_eligible
        })
        
    return jsonify(result), 200

# 2. Apply for Placement Drive
@student_bp.route('/apply', methods=['POST'])
def apply_drive():
    data = request.get_json()
    # Frontend jo student_id bhej raha hai wo asal mein User ID hai
    user_id = data.get('student_id') 
    drive_id = data.get('drive_id')

    student = get_student_profile_by_user(user_id)
    drive = PlacementDrive.query.get(drive_id)

    if not student or not drive or drive.status != 'Approved':
        return jsonify({"message": "Invalid request or drive not available."}), 404
        
    # Deadline Check
    if datetime.utcnow() > drive.application_deadline:
        return jsonify({"message": "Application deadline has passed."}), 400

    # Eligibility Check
    if student.cgpa < drive.eligibility_cgpa or student.grad_year != drive.eligibility_year:
        return jsonify({"message": "You do not meet eligibility criteria."}), 400

    # Duplicate Check (Yahan asal profile ID use hogi)
    existing_app = Application.query.filter_by(student_id=student.id, drive_id=drive_id).first()
    if existing_app:
        return jsonify({"message": "Already applied."}), 400

    new_application = Application(
        student_id=student.id, # 🚨 Fixed: Database ko actual Student ID di
        drive_id=drive_id,
        status='Applied'
    )
    
    db.session.add(new_application)
    db.session.commit()
    
    return jsonify({"message": "Successfully applied!"}), 201

# 3. View Application History
@student_bp.route('/applications/<int:user_id>', methods=['GET'])
def get_applications(user_id):
    student = get_student_profile_by_user(user_id)
    if not student:
        return jsonify([]), 404
        
    # 🚨 Fixed: Pehle profile dhoondhi, phir uski ID se applications nikale
    apps = Application.query.filter_by(student_id=student.id).all()
    result = [{
        "application_id": app.id,
        "company_name": app.drive.company.company_name,
        "job_title": app.drive.job_title,
        "application_date": app.application_date.strftime("%Y-%m-%d"),
        "status": app.status
    } for app in apps]
    
    return jsonify(result), 200

# 4. Edit Profile & Upload Resume
@student_bp.route('/profile/<int:user_id>', methods=['PUT'])
def update_profile(user_id):
    student = get_student_profile_by_user(user_id)
    if not student:
        return jsonify({"message": "Student not found"}), 404

    # Form data handling
    if 'name' in request.form: student.name = request.form['name']
    if 'branch' in request.form: student.branch = request.form['branch']
    if 'cgpa' in request.form: student.cgpa = float(request.form['cgpa'])
    if 'grad_year' in request.form: student.grad_year = int(request.form['grad_year'])

    # Handle Resume Upload
    if 'resume' in request.files:
        file = request.files['resume']
        if file.filename != '':
            filename = secure_filename(file.filename)
            upload_folder = 'uploads/resumes'
            os.makedirs(upload_folder, exist_ok=True)
            file_path = os.path.join(upload_folder, f"student_{student.id}_{filename}")
            file.save(file_path)
            student.resume_url = file_path

    db.session.commit()
    return jsonify({"message": "Profile updated!", "resume_url": student.resume_url}), 200

# 5. Chat with Company (Updated for No-Security Fallback)
@student_bp.route('/applications/<int:app_id>/chat', methods=['GET', 'POST'])
def student_chat(app_id):
    app = Application.query.get(app_id)
    if not app:
        return jsonify({"message": "Application not found"}), 404

    if request.method == 'GET':
        messages = ChatMessage.query.filter_by(application_id=app.id).order_by(ChatMessage.timestamp.asc()).all()
        return jsonify([{
            "sender_id": msg.sender_id,
            "message": msg.message,
            "timestamp": msg.timestamp.strftime("%Y-%m-%d %H:%M:%S")
        } for msg in messages]), 200

    if request.method == 'POST':
        data = request.get_json()
        
        # BYPASS LOGIC: Agar student_user_id null hai, toh app.student.user_id le lo ya default 1 daal do
        sender_id = data.get('student_user_id')
        if not sender_id:
            sender_id = app.student.user_id if hasattr(app, 'student') else 1

        new_msg = ChatMessage(
            application_id=app.id,
            sender_id=sender_id,
            message=data['message']
        )
        db.session.add(new_msg)
        db.session.commit()
        return jsonify({"message": "Message sent!"}), 201

# 6. View Scheduled Interviews
@student_bp.route('/interviews/<int:user_id>', methods=['GET'])
def get_interviews(user_id):
    student = get_student_profile_by_user(user_id)
    if not student:
        return jsonify([]), 404
        
    applications = Application.query.filter_by(student_id=student.id).all()
    app_ids = [app.id for app in applications]
    
    interviews = Interview.query.filter(Interview.application_id.in_(app_ids)).all()
    
    result = [{
        "company": i.application.drive.company.company_name,
        "job_title": i.application.drive.job_title,
        "round_name": i.round_name,
        "date": i.interview_date.strftime("%Y-%m-%d"),
        "time": i.interview_time.strftime("%H:%M"),
        "meeting_link": i.meeting_link,
        "status": i.status
    } for i in interviews]
    
    return jsonify(result), 200
    
# 7. Manage Profile (Resume Builder)
# 🚨 Dhyan de: Maine iska naam '/profile/manage/' kar diya hai kyunki '/profile/' upar route 4 ne le liya tha
@student_bp.route('/profile/manage/<int:user_id>', methods=['GET', 'PUT', 'POST'])
def manage_profile(user_id):
    student = get_student_profile_by_user(user_id)
    
    if not student:
        return jsonify({"message": "Student not found"}), 404

    # GET request: Resume Builder ko data dene ke liye
    if request.method == 'GET':
        return jsonify({
            "name": student.user.name if student.user and hasattr(student.user, 'name') else "",
            "email": student.user.email if student.user else "",
            "branch": student.branch or "",
            "cgpa": student.cgpa or ""
        }), 200

    # PUT/POST request: Profile update karne ke liye
    if request.method in ['PUT', 'POST']:
        data = request.get_json()
        student.branch = data.get('branch', student.branch)
        student.cgpa = data.get('cgpa', student.cgpa)
        db.session.commit()
        return jsonify({"message": "Profile updated!"}), 200