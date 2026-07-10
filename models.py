from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# Initialize SQLAlchemy
db = SQLAlchemy()


class Resume(db.Model):
    __tablename__ = "resumes"

    # Primary Key
    id = db.Column(db.Integer, primary_key=True)

    # User Information
    full_name = db.Column(db.String(100), nullable=True)
    email = db.Column(db.String(120), nullable=True)

    # Resume Information
    filename = db.Column(db.String(255), nullable=False)
    upload_date = db.Column(db.DateTime, default=datetime.utcnow)

    # AI Analysis
    ats_score = db.Column(db.Integer, nullable=True)
    skills = db.Column(db.Text, nullable=True)
    missing_skills = db.Column(db.Text, nullable=True)
    summary = db.Column(db.Text, nullable=True)
    grammar_feedback = db.Column(db.Text, nullable=True)
    suggestions = db.Column(db.Text, nullable=True)

    def __repr__(self):
        return f"<Resume {self.filename}>"