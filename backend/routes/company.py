# from flask import Blueprint, jsonify, request
# from models import db, User, CompanyProfile, PlacementDrive, Application, ChatMessage, Interview
# from datetime import datetime

# company_bp = Blueprint('company', __name__)

# # --- UPDATED HELPER ---
# # Ab security nahi hai, toh hum seedha ID se company profile fetch karenge
# def get_company_profile(company_id):
#     return CompanyProfile.query.filter_by(id=company_id).first()

# # 1. Company Dashboard
# @company_bp.route('/dashboard/<int:company_id>', methods=['GET'])
# def dashboard(company_id):
#     company = get_company_profile(company_id)
#     if not company:
#         return jsonify({"message": "Company profile not found"}), 404

#     drives = PlacementDrive.query.filter_by(company_id=company.id).all()
#     drive_stats = []
    
#     for drive in drives:
#         applicant_count = Application.query.filter_by(drive_id=drive.id).count()
#         drive_stats.append({
#             "id": drive.id,
#             "job_title": drive.job_title,
#             "status": drive.status, 
#             "total_applicants": applicant_count
#         })

#     return jsonify({
#         "company_details": {
#             "name": company.company_name,
#             "hr_contact": company.hr_contact,
#             "status": company.approval_status
#         },
#         "drives": drive_stats
#     }), 200

# # 2. Create Placement Drive
# @company_bp.route('/drives', methods=['POST'])
# def create_drive():
#     data = request.get_json()
#     company_id = data.get('company_id') # Frontend se company_id bhejna padega body mein
    
#     company = get_company_profile(company_id)
#     if not company:
#         return jsonify({"message": "Invalid company ID"}), 404
        
#     # Check if company is approved by Admin (Optional: isko bhi hata sakte ho agar bypass karna hai)
#     if company.approval_status != 'Approved':
#         return jsonify({"message": "Cannot create drive. Your profile is pending Admin approval."}), 403

#     try:
#         deadline = datetime.strptime(data['application_deadline'], "%Y-%m-%d")
#     except ValueError:
#         return jsonify({"message": "Invalid date format. Use YYYY-MM-DD"}), 400

#     new_drive = PlacementDrive(
#         company_id=company.id,
#         job_title=data['job_title'],
#         job_description=data['job_description'],
#         eligibility_branch=data['eligibility_branch'],
#         eligibility_cgpa=float(data['eligibility_cgpa']),
#         eligibility_year=int(data['eligibility_year']),
#         application_deadline=deadline,
#         status='Pending'
#     )
    
#     db.session.add(new_drive)
#     db.session.commit()
#     return jsonify({"message": "Placement drive created successfully! Pending Admin approval."}), 201

# # 3. View Student Applications for a specific drive
# @company_bp.route('/drives/<int:drive_id>/applications', methods=['GET'])
# def view_applications(drive_id):
#     # Verify the drive exists
#     drive = PlacementDrive.query.get(drive_id)
#     if not drive:
#         return jsonify({"message": "Placement drive not found"}), 404
        
#     applications = Application.query.filter_by(drive_id=drive_id).all()
#     result = [{
#         "application_id": app.id,
#         "student_name": app.student.name,
#         "branch": app.student.branch,
#         "cgpa": app.student.cgpa,
#         "resume": app.student.resume_url,
#         "status": app.status
#     } for app in applications]
    
#     return jsonify(result), 200

# # 4. Shortlist Student & Trigger Automated Chat
# @company_bp.route('/applications/<int:app_id>/status', methods=['PUT'])
# def update_application_status(app_id):
#     data = request.get_json()
#     new_status = data.get('status')
    
#     app = Application.query.get(app_id)
#     if not app:
#         return jsonify({"message": "Application not found"}), 404
        
#     app.status = new_status
    
#     if new_status == 'Shortlisted':
#         # Automated message trigger
#         # Sender ID ke liye hum company ke associated user ki ID uthayenge
#         company_user_id = app.drive.company.user_id
        
#         existing_msg = ChatMessage.query.filter_by(application_id=app.id, sender_id=company_user_id).first()
#         if not existing_msg:
#             auto_msg = ChatMessage(
#                 application_id=app.id,
#                 sender_id=company_user_id,
#                 message="congratulations you have been short listed we will let you know about the next steps"
#             )
#             db.session.add(auto_msg)

#     db.session.commit()
#     return jsonify({"message": f"Application status updated to {new_status}!"}), 200

# # # 5. Chat with Student
# # @company_bp.route('/applications/<int:app_id>/chat', methods=['GET', 'POST'])
# # def handle_chat(app_id):
# #     app = Application.query.get(app_id)
# #     if not app:
# #         return jsonify({"message": "Application not found"}), 404
        
# #     if request.method == 'GET':
# #         messages = ChatMessage.query.filter_by(application_id=app.id).order_by(ChatMessage.timestamp.asc()).all()
# #         return jsonify([{
# #             "sender_id": msg.sender_id,
# #             "message": msg.message,
# #             "timestamp": msg.timestamp.strftime("%Y-%m-%d %H:%M:%S")
# #         } for msg in messages]), 200

# #     if request.method == 'POST':
# #         data = request.get_json()
# #         # Frontend se sender_id bhejna padega (Company user ID)
# #         new_msg = ChatMessage(
# #             application_id=app.id,
# #             sender_id=data['sender_id'],
# #             message=data['message']
# #         )
# #         db.session.add(new_msg)
# #         db.session.commit()
# #         return jsonify({"message": "Message sent successfully!"}), 201





# # 5. Chat with Student (Updated for No-Security)
# @company_bp.route('/applications/<int:app_id>/chat', methods=['GET', 'POST'])
# def handle_chat(app_id):
#     app = Application.query.get(app_id)
#     if not app:
#         return jsonify({"message": "Application not found"}), 404
        
#     if request.method == 'GET':
#         messages = ChatMessage.query.filter_by(application_id=app.id).order_by(ChatMessage.timestamp.asc()).all()
#         return jsonify([{
#             "sender_id": msg.sender_id,
#             "message": msg.message,
#             "timestamp": msg.timestamp.strftime("%Y-%m-%d %H:%M:%S")
#         } for msg in messages]), 200

#     if request.method == 'POST':
#         data = request.get_json()
        
#         # FIX: Agar frontend ne sender_id nahi bheji, toh drive owner ki ID le lo
#         sender_id = data.get('sender_id') or app.drive.company.user_id
        
#         new_msg = ChatMessage(
#             application_id=app.id,
#             sender_id=sender_id,
#             message=data['message']
#         )
#         db.session.add(new_msg)
#         db.session.commit()
#         return jsonify({"message": "Message sent successfully!"}), 201



# # 6. Schedule Interview
# @company_bp.route('/applications/<int:app_id>/interview', methods=['POST'])
# def schedule_interview(app_id):
#     app = Application.query.get(app_id)
#     if not app:
#         return jsonify({"message": "Application not found"}), 404
        
#     data = request.get_json()
    
#     try:
#         i_date = datetime.strptime(data['interview_date'], "%Y-%m-%d").date()
#         i_time = datetime.strptime(data['interview_time'], "%H:%M").time()
#     except ValueError:
#         return jsonify({"message": "Invalid date/time format. Use YYYY-MM-DD and HH:MM"}), 400

#     new_interview = Interview(
#         application_id=app.id,
#         interview_date=i_date,
#         interview_time=i_time,
#         meeting_link=data.get('meeting_link', ''),
#         round_name=data.get('round_name', 'Technical Round')
#     )
    
#     db.session.add(new_interview)
#     db.session.commit()
#     return jsonify({"message": "Interview scheduled successfully!"}), 201










from flask import Blueprint, jsonify, request
from models import db, User, CompanyProfile, PlacementDrive, Application, ChatMessage, Interview
from datetime import datetime

company_bp = Blueprint('company', __name__)

# --- UPDATED HELPER (Crucial Fix) ---
# Ab security nahi hai, frontend se User ID aa rahi hai (jaise ID 7).
# Humein CompanyProfile table mein 'user_id' column par filter lagana hai.
def get_company_profile_by_user(user_id):
    return CompanyProfile.query.filter_by(user_id=user_id).first()

# 1. Company Dashboard (Updated Route Signature)
# Frontend ab 'user_id' bhej raha hai URL mein (jaise /api/company/dashboard/7)
@company_bp.route('/dashboard/<int:user_id>', methods=['GET'])
def dashboard(user_id):
    # Naya helper function use kiya jo user_id se company profile dhoondhega
    company = get_company_profile_by_user(user_id)
    
    if not company:
        # Agar user active hai par uski company profile nahi mili
        return jsonify({"message": "Company profile not found for this user ID"}), 404

    # Drives dhoondhne ke liye hum asali CompanyProfile.id use karenge
    drives = PlacementDrive.query.filter_by(company_id=company.id).all()
    drive_stats = []
    
    for drive in drives:
        applicant_count = Application.query.filter_by(drive_id=drive.id).count()
        drive_stats.append({
            "id": drive.id,
            "job_title": drive.job_title,
            "status": drive.status, 
            "total_applicants": applicant_count
        })

    return jsonify({
        "company_details": {
            "name": company.company_name,
            "hr_contact": company.hr_contact,
            "status": company.approval_status
        },
        "drives": drive_stats
    }), 200

# 2. Create Placement Drive (Updated Helper Usage)
@company_bp.route('/drives', methods=['POST'])
def create_drive():
    data = request.get_json()
    
    # Frontend se yahan bhi 'user_id' hi aayega 'company_id' ke naam se
    user_id = data.get('company_id') 
    
    # Naya helper use karo
    company = get_company_profile_by_user(user_id)
    
    if not company:
        return jsonify({"message": "Invalid company ID or user not found"}), 404
        
    # Check if company is approved by Admin (Security Disabled, keeping logic as-is)
    if company.approval_status != 'Approved':
        # Agar college project mein approval bypass karna hai, toh is if-block ko comment kar do
        return jsonify({"message": "Cannot create drive. Your profile is pending Admin approval."}), 403

    try:
        deadline = datetime.strptime(data['application_deadline'], "%Y-%m-%d")
    except ValueError:
        return jsonify({"message": "Invalid date format. Use YYYY-MM-DD"}), 400

    new_drive = PlacementDrive(
        company_id=company.id, # Asali Company Profile ID save hogi
        job_title=data['job_title'],
        job_description=data['job_description'],
        eligibility_branch=data['eligibility_branch'],
        eligibility_cgpa=float(data['eligibility_cgpa']),
        eligibility_year=int(data['eligibility_year']),
        application_deadline=deadline,
        status='Pending' # Admins approved drives usually
    )
    
    db.session.add(new_drive)
    db.session.commit()
    return jsonify({"message": "Placement drive created successfully! Pending Admin approval."}), 201

# 3. View Student Applications for a specific drive (Unchanged)
@company_bp.route('/drives/<int:drive_id>/applications', methods=['GET'])
def view_applications(drive_id):
    # Verify the drive exists
    drive = PlacementDrive.query.get(drive_id)
    if not drive:
        return jsonify({"message": "Placement drive not found"}), 404
        
    applications = Application.query.filter_by(drive_id=drive_id).all()
    result = [{
        "application_id": app.id,
        "student_name": app.student.name,
        "branch": app.student.branch,
        "cgpa": app.student.cgpa,
        "resume": app.student.resume_url,
        "status": app.status
    } for app in applications]
    
    return jsonify(result), 200

# 4. Shortlist Student & Trigger Automated Chat (Unchanged)
@company_bp.route('/applications/<int:app_id>/status', methods=['PUT'])
def update_application_status(app_id):
    data = request.get_json()
    new_status = data.get('status')
    
    app = Application.query.get(app_id)
    if not app:
        return jsonify({"message": "Application not found"}), 404
        
    app.status = new_status
    
    if new_status == 'Shortlisted':
        # Automated message trigger
        # Sender ID ke liye hum company ke associated user ki ID uthayenge
        company_user_id = app.drive.company.user_id
        
        existing_msg = ChatMessage.query.filter_by(application_id=app.id, sender_id=company_user_id).first()
        if not existing_msg:
            auto_msg = ChatMessage(
                application_id=app.id,
                sender_id=company_user_id,
                message="congratulations you have been short listed we will let you know about the next steps"
            )
            db.session.add(auto_msg)

    db.session.commit()
    return jsonify({"message": f"Application status updated to {new_status}!"}), 200

# 5. Chat with Student (Unchanged)
@company_bp.route('/applications/<int:app_id>/chat', methods=['GET', 'POST'])
def handle_chat(app_id):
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
        
        # FIX: Agar frontend ne sender_id nahi bheji, toh drive owner ki ID le lo
        sender_id = data.get('sender_id') or app.drive.company.user_id
        
        new_msg = ChatMessage(
            application_id=app.id,
            sender_id=sender_id,
            message=data['message']
        )
        db.session.add(new_msg)
        db.session.commit()
        return jsonify({"message": "Message sent successfully!"}), 201

# 6. Schedule Interview (Unchanged)
@company_bp.route('/applications/<int:app_id>/interview', methods=['POST'])
def schedule_interview(app_id):
    app = Application.query.get(app_id)
    if not app:
        return jsonify({"message": "Application not found"}), 404
        
    data = request.get_json()
    
    try:
        i_date = datetime.strptime(data['interview_date'], "%Y-%m-%d").date()
        i_time = datetime.strptime(data['interview_time'], "%H:%M").time()
    except ValueError:
        return jsonify({"message": "Invalid date/time format. Use YYYY-MM-DD and HH:MM"}), 400

    new_interview = Interview(
        application_id=app.id,
        interview_date=i_date,
        interview_time=i_time,
        meeting_link=data.get('meeting_link', ''),
        round_name=data.get('round_name', 'Technical Round')
    )
    
    db.session.add(new_interview)
    db.session.commit()
    return jsonify({"message": "Interview scheduled successfully!"}), 201