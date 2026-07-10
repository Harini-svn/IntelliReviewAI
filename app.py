from flask import Flask, render_template, request
from models import db
from resume_parser import extract_text
from ai_analyzer import analyze_resume
import os

app = Flask(__name__)

# ----------------------------
# Database Configuration
# ----------------------------
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# ----------------------------
# Upload Folder Configuration
# ----------------------------
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ----------------------------
# Initialize Database
# ----------------------------
db.init_app(app)

with app.app_context():
    db.create_all()

# ----------------------------
# Home Page
# ----------------------------
@app.route("/")
def home():
    return render_template("index.html")

# ----------------------------
# Upload Resume
# ----------------------------
@app.route("/upload", methods=["POST"])
def upload():

    if "resume" not in request.files:
        return "No file selected."

    file = request.files["resume"]

    if file.filename == "":
        return "Please select a file."

    # Allow only PDF and DOCX
    allowed_extensions = {"pdf", "docx"}

    extension = file.filename.rsplit(".", 1)[1].lower()

    if extension not in allowed_extensions:
        return "Only PDF and DOCX files are allowed."

    # Save file
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    # Extract resume text
    resume_text = extract_text(filepath)

    # Analyze with Gemini AI
    analysis = analyze_resume(resume_text)

    # Display result page
    return render_template(
        "report.html",
        filename=file.filename,
        analysis=analysis
    )


# ----------------------------
# Run Application
# ----------------------------
if __name__ == "__main__":
    app.run(debug=True)