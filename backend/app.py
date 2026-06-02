import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.security import generate_password_hash
import google.generativeai as genai
from flask_jwt_extended import JWTManager
from models import db, User
from routes.auth import auth_bp
from routes.admin import admin_bp
from routes.company import company_bp
from routes.student import student_bp

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('SQLALCHEMY_DATABASE_URI', 'sqlite:///ppa.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'super-secret-placement-key')
app.config['UPLOAD_FOLDER'] = os.getenv('UPLOAD_FOLDER', os.path.join(os.getcwd(), 'uploads', 'resumes'))
app.config['PORT'] = int(os.getenv('PORT', '5000'))

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

CORS(app, resources={r"/api/*": {"origins": "*"}}, expose_headers=["Authorization"])

db.init_app(app)
jwt = JWTManager(app)

app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(admin_bp, url_prefix='/api/admin')
app.register_blueprint(company_bp, url_prefix='/api/company')
app.register_blueprint(student_bp, url_prefix='/api/student')









MY_API_KEY = os.getenv('GENAI_API_KEY') or os.getenv('GOOGLE_API_KEY')
if not MY_API_KEY:
    print('WARNING: GENAI_API_KEY is not set. /api/chatbot will be unavailable.')
else:
    genai.configure(api_key=MY_API_KEY)

client = genai if MY_API_KEY else None

@app.route('/api/chatbot', methods=['POST'])
def placement_ai():
    data = request.get_json()
    user_message = data.get('message', '')
    
    if not user_message:
        return jsonify({"reply": "Kuch toh pucho!"}), 400

    if client is None:
        return jsonify({"reply": "AI service unavailable."}), 503

    try:
        # 3. Model name wahi dalo jo screenshot mein hai: gemini-3-flash-preview
        model = client.GenerativeModel("models/gemini-3-flash-preview")
        chat = model.start_chat()
        response = chat.send_message(f"You are a placement guide. User query: {user_message}")
        
        # 4. Response handle karo
        bot_reply = getattr(response, 'text', None) or str(response) or "Sorry, I couldn't get a response."
        return jsonify({"reply": bot_reply}), 200
        
    except Exception as e:
        print(f"DEBUG ERROR: {e}")
        return jsonify({"reply": "AI service busy. Try again!"}), 500


















    




def setup_database():
    with app.app_context():
        db.create_all()
        admin = User.query.filter_by(role='admin').first()
        if not admin:
            hashed_password = generate_password_hash('admin123', method='pbkdf2:sha256')
            new_admin = User(email='admin@institute.com', password=hashed_password, role='admin')
            db.session.add(new_admin)
            db.session.commit()
            print("Database created and Default Admin initialized!")

if __name__ == '__main__':
    setup_database()
    app.run(debug=True, port=app.config['PORT'])