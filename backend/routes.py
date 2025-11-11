from flask import Blueprint, request, jsonify, send_file
from werkzeug.utils import secure_filename
from werkzeug.exceptions import RequestEntityTooLarge
import os
import json
import csv
import io
from datetime import datetime
from models import db, Resume, SearchQuery
from parsers import ResumeParser
from config import Config

api_bp = Blueprint('api', __name__, url_prefix='/api')

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in Config.ALLOWED_EXTENSIONS

@api_bp.route('/upload', methods=['POST'])
def upload_resume():
    """Upload and parse resume file"""
    try:
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': f'File type not allowed. Allowed: {", ".join(Config.ALLOWED_EXTENSIONS)}'}), 400
        
        # Save file
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
        filename = timestamp + filename
        filepath = os.path.join(Config.UPLOAD_FOLDER, filename)
        file.save(filepath)
        
        # Parse resume
        parser = ResumeParser()
        parsed_data = parser.parse_file(filepath)
        
        # Save to database
        resume = Resume(
            filename=filename,
            original_filename=file.filename,
            email=parsed_data.get('email'),
            phone=parsed_data.get('phone'),
            location=parsed_data.get('location'),
            full_text=parsed_data.get('full_text'),
            skills=parsed_data.get('skills', []),
            experience=parsed_data.get('experience', []),
            education=parsed_data.get('education', []),
            file_path=filepath
        )
        
        db.session.add(resume)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Resume uploaded and parsed successfully',
            'resume': resume.to_dict()
        }), 201
    
    except RequestEntityTooLarge:
        return jsonify({'error': 'File too large. Maximum size: 5MB'}), 413
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_bp.route('/search', methods=['GET'])
def search_resumes():
    """Search and filter resumes by keywords"""
    try:
        keywords = request.args.get('keywords', '').strip()
        
        if not keywords:
            return jsonify({'error': 'Please provide keywords'}), 400
        
        # Parse keywords
        keyword_list = [k.strip().lower() for k in keywords.split(',')]
        
        # Get all resumes
        all_resumes = Resume.query.all()
        
        # Calculate match scores
        results = []
        for resume in all_resumes:
            match_score = ResumeParser.calculate_match_score(resume.skills, keyword_list)
            
            # Also search in full text
            text_match = sum(1 for kw in keyword_list if kw in resume.full_text.lower())
            text_match_score = (text_match / len(keyword_list)) * 50 if len(keyword_list) > 0 else 0
            
            total_score = (match_score * 0.6) + (text_match_score * 0.4)
            
            if total_score > 0:
                resume.match_score = total_score
                db.session.commit()
                results.append(resume.to_dict())
        
        # Sort by match score
        results.sort(key=lambda x: x['match_score'], reverse=True)
        
        # Save search query
        search_query = SearchQuery(
            query=keywords,
            results_count=len(results)
        )
        db.session.add(search_query)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'count': len(results),
            'results': results
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/resumes', methods=['GET'])
def get_all_resumes():
    """Get all uploaded resumes"""
    try:
        resumes = Resume.query.order_by(Resume.uploaded_at.desc()).all()
        return jsonify({
            'success': True,
            'count': len(resumes),
            'resumes': [r.to_dict() for r in resumes]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/resume/<int:resume_id>', methods=['GET'])
def get_resume(resume_id):
    """Get specific resume details"""
    try:
        resume = Resume.query.get(resume_id)
        
        if not resume:
            return jsonify({'error': 'Resume not found'}), 404
        
        return jsonify({
            'success': True,
            'resume': resume.to_dict(include_text=True)
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/resume/<int:resume_id>', methods=['DELETE'])
def delete_resume(resume_id):
    """Delete resume"""
    try:
        resume = Resume.query.get(resume_id)
        
        if not resume:
            return jsonify({'error': 'Resume not found'}), 404
        
        # Delete file
        if os.path.exists(resume.file_path):
            os.remove(resume.file_path)
        
        # Delete from database
        db.session.delete(resume)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Resume deleted successfully'
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_bp.route('/download/json', methods=['GET'])
def download_json():
    """Download search results as JSON"""
    try:
        # Get all resumes
        resumes = Resume.query.all()
        data = [r.to_dict() for r in resumes]
        
        # Create JSON file
        output = io.BytesIO()
        output.write(json.dumps(data, indent=2, default=str).encode())
        output.seek(0)
        
        return send_file(
            output,
            mimetype='application/json',
            as_attachment=True,
            download_name=f'resumes_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
        )
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/download/csv', methods=['GET'])
def download_csv():
    """Download search results as CSV"""
    try:
        resumes = Resume.query.all()
        
        output = io.StringIO()
        writer = csv.writer(output)
        
        # Header
        writer.writerow(['ID', 'Filename', 'Email', 'Phone', 'Location', 'Skills', 'Match Score', 'Uploaded At'])
        
        # Rows
        for resume in resumes:
            skills_str = ', '.join(resume.skills) if resume.skills else ''
            writer.writerow([
                resume.id,
                resume.original_filename,
                resume.email or '',
                resume.phone or '',
                resume.location or '',
                skills_str,
                resume.match_score,
                resume.uploaded_at.strftime('%Y-%m-%d %H:%M:%S') if resume.uploaded_at else ''
            ])
        
        output.seek(0)
        output_bytes = io.BytesIO(output.getvalue().encode())
        
        return send_file(
            output_bytes,
            mimetype='text/csv',
            as_attachment=True,
            download_name=f'resumes_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
        )
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/clear-all', methods=['DELETE'])
def clear_all():
    """Clear all resumes (for testing/demo purposes)"""
    try:
        # Delete all files
        resumes = Resume.query.all()
        for resume in resumes:
            if os.path.exists(resume.file_path):
                try:
                    os.remove(resume.file_path)
                except:
                    pass
        
        # Delete from database
        db.session.query(Resume).delete()
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'All resumes cleared successfully'
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_bp.route('/stats', methods=['GET'])
def get_stats():
    """Get application statistics"""
    try:
        total_resumes = Resume.query.count()
        total_searches = SearchQuery.query.count()
        recent_searches = SearchQuery.query.order_by(SearchQuery.searched_at.desc()).limit(5).all()
        
        return jsonify({
            'success': True,
            'stats': {
                'total_resumes': total_resumes,
                'total_searches': total_searches,
                'recent_searches': [
                    {
                        'query': s.query,
                        'results': s.results_count,
                        'searched_at': s.searched_at.isoformat()
                    }
                    for s in recent_searches
                ]
            }
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
