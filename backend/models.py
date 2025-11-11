from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()

class Resume(db.Model):
    """Resume model for database"""
    __tablename__ = 'resumes'
    
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(255), nullable=False)
    original_filename = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255), index=True)
    phone = db.Column(db.String(20))
    location = db.Column(db.String(255))
    full_text = db.Column(db.Text)
    skills = db.Column(db.JSON, default=list)
    experience = db.Column(db.JSON, default=list)
    education = db.Column(db.JSON, default=list)
    match_score = db.Column(db.Float, default=0, index=True)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    file_path = db.Column(db.String(500))
    
    def __repr__(self):
        return f'<Resume {self.original_filename}>'
    
    def to_dict(self, include_text=False):
        """Convert resume to dictionary"""
        data = {
            'id': self.id,
            'filename': self.original_filename,
            'email': self.email,
            'phone': self.phone,
            'location': self.location,
            'skills': self.skills or [],
            'experience': self.experience or [],
            'education': self.education or [],
            'match_score': self.match_score,
            'uploaded_at': self.uploaded_at.isoformat() if self.uploaded_at else None,
        }
        if include_text:
            data['full_text'] = self.full_text
        return data

class SearchQuery(db.Model):
    """Search query model for analytics"""
    __tablename__ = 'search_queries'
    
    id = db.Column(db.Integer, primary_key=True)
    query = db.Column(db.Text, nullable=False)
    results_count = db.Column(db.Integer)
    searched_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    
    def __repr__(self):
        return f'<SearchQuery {self.query}>'

class SkillCategory(db.Model):
    """Skill category model for better matching"""
    __tablename__ = 'skill_categories'
    
    id = db.Column(db.Integer, primary_key=True)
    category_name = db.Column(db.String(100), unique=True, nullable=False)
    keywords = db.Column(db.JSON, default=list)
    
    def __repr__(self):
        return f'<SkillCategory {self.category_name}>'
