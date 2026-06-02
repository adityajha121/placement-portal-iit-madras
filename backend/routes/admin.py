from flask import Blueprint, jsonify, request
from models import db, User, StudentProfile, CompanyProfile, PlacementDrive, Application

admin_bp = Blueprint('admin', __name__)

# 1. Admin Dashboard Stats
@admin_bp.route('/dashboard', methods=['GET'])
def admin_dashboard():
    # Saara data fetch karo bina kisi restriction ke
    total_students = StudentProfile.query.count()
    total_companies = CompanyProfile.query.count()
    total_drives = PlacementDrive.query.count()
    total_apps = Application.query.count()
    
    # Pie Chart Data
    applied = Application.query.filter_by(status='Applied').count()
    shortlisted = Application.query.filter_by(status='Shortlisted').count()
    selected = Application.query.filter_by(status='Selected').count()
    rejected = Application.query.filter_by(status='Rejected').count()
    
    return jsonify({
        "stats": {
            "students": total_students,
            "companies": total_companies,
            "drives": total_drives,
            "applications": total_apps
        },
        "pie_chart_data": [applied, shortlisted, selected, rejected]
    }), 200

# 2. Get Pending Companies
@admin_bp.route('/companies/pending', methods=['GET'])
def get_pending_companies():
    pending_companies = CompanyProfile.query.filter_by(approval_status='Pending').all()
    result = [{
        "id": c.id, 
        "company_name": c.company_name, 
        "hr_contact": c.hr_contact, 
        "website": c.website
    } for c in pending_companies]
    return jsonify(result), 200

# 3. Approve or Reject Company Registrations
@admin_bp.route('/companies/<action>/<int:company_id>', methods=['PUT'])
def handle_company(action, company_id):
    company = CompanyProfile.query.get(company_id)
    if not company:
        return jsonify({"message": "Company not found"}), 404
        
    if action == 'approve':
        company.approval_status = 'Approved'
    elif action == 'reject':
        company.approval_status = 'Rejected'
    else:
        return jsonify({"message": "Invalid action"}), 400
        
    db.session.commit()
    return jsonify({"message": f"Company {action}d successfully!"}), 200

# 4. Pending Placement Drives
@admin_bp.route('/drives/pending', methods=['GET'])
def get_pending_drives():
    drives = PlacementDrive.query.filter_by(status='Pending').all()
    result = [{"id": d.id, "title": d.job_title, "company": d.company.company_name} for d in drives]
    return jsonify(result), 200

# 5. Handle Placement Drives
@admin_bp.route('/drives/<action>/<int:drive_id>', methods=['PUT'])
def handle_drive(action, drive_id):
    drive = PlacementDrive.query.get(drive_id)
    if not drive:
        return jsonify({"message": "Drive not found"}), 404
        
    if action == 'approve':
        drive.status = 'Approved'
    elif action == 'reject':
        drive.status = 'Rejected'
    else:
        return jsonify({"message": "Invalid action"}), 400
        
    db.session.commit()
    return jsonify({"message": f"Placement drive {action}d successfully!"}), 200

# 6. View all student applications
@admin_bp.route('/applications', methods=['GET'])
def all_applications():
    apps = Application.query.all()
    result = [{
        "application_id": a.id,
        "student_name": a.student.name,
        "drive_title": a.drive.job_title,
        "company": a.drive.company.company_name,
        "status": a.status,
        "date": a.application_date.strftime("%Y-%m-%d")
    } for a in apps]
    return jsonify(result), 200

# # 7. Search companies and students
# @admin_bp.route('/search', methods=['GET'])
# def search():
#     query = request.args.get('q', '').lower()
#     search_type = request.args.get('type', 'all') 
    
#     results = {"students": [], "companies": []}
    
#     if search_type in ['student', 'all']:
#         students = StudentProfile.query.filter(StudentProfile.name.ilike(f"%{query}%")).all()
#         results['students'] = [{
#             "id": s.id, 
#             "user_id": s.user_id,
#             "name": s.name, 
#             "branch": s.branch,
#             "is_active": s.user.is_active
#         } for s in students]
        
#     if search_type in ['company', 'all']:
#         companies = CompanyProfile.query.filter(CompanyProfile.company_name.ilike(f"%{query}%")).all()
#         results['companies'] = [{
#             "id": c.id, 
#             "name": c.company_name, 
#             "status": c.approval_status,
#             "hr_contact": c.hr_contact,
#             "website": c.website
#         } for c in companies]
        
#     return jsonify(results), 200




# 7. Search companies and students (Updated to include block status)
@admin_bp.route('/search', methods=['GET'])
def search():
    query = request.args.get('q', '').lower()
    search_type = request.args.get('type', 'all') 
    
    results = {"students": [], "companies": []}
    
    if search_type in ['student', 'all']:
        students = StudentProfile.query.filter(StudentProfile.name.ilike(f"%{query}%")).all()
        results['students'] = [{
            "id": s.id, 
            "user_id": s.user_id,
            "name": s.name, 
            "branch": s.branch,
            "is_active": s.user.is_active
        } for s in students]
        
    if search_type in ['company', 'all']:
        companies = CompanyProfile.query.filter(CompanyProfile.company_name.ilike(f"%{query}%")).all()
        results['companies'] = [{
            "id": c.id, 
            "user_id": c.user_id, # Yeh zaroori hai block karne ke liye
            "company_name": c.company_name, 
            "status": c.approval_status,
            "hr_contact": c.hr_contact,
            "website": c.website,
            "is_active": c.user.is_active # Account block hai ya nahi
        } for c in companies]
        
    return jsonify(results), 200








# 8. Blacklist or deactivate users
@admin_bp.route('/users/deactivate/<int:user_id>', methods=['PUT'])
def deactivate_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({"message": "User not found"}), 404
    
    if user.role == 'admin':
        return jsonify({"message": "Cannot deactivate admin"}), 400
        
    user.is_active = not user.is_active 
    status_msg = "deactivated" if not user.is_active else "reactivated"
    
    db.session.commit()
    return jsonify({"message": f"User account {status_msg} successfully!"}), 200