import os
from flask import Flask, render_template, jsonify, send_from_directory, request
from flask_cors import CORS
from config import config, Config
from models import db
from routes import api_bp

def create_app(config_name=None):
    """Application factory"""
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'development')
    
    # Get correct paths
    backend_dir = os.path.dirname(os.path.abspath(__file__))
    frontend_dir = os.path.join(backend_dir, '..', 'frontend')
    
    app = Flask(__name__, template_folder=frontend_dir, static_folder=frontend_dir, static_url_path='')
    
    # Load configuration
    app.config.from_object(config[config_name])
    Config.init_app(app)
    
    # Initialize extensions
    db.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    
    # Register blueprints
    app.register_blueprint(api_bp)
    
    # Serve frontend files
    @app.route('/')
    def index():
        return send_from_directory(frontend_dir, 'index.html')
    
    @app.route('/<path:filename>')
    def serve_static(filename):
        return send_from_directory(frontend_dir, filename)
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        # Try to serve index.html for client-side routing
        if request.path.startswith('/api/'):
            return jsonify({'error': 'Not found'}), 404
        return send_from_directory(frontend_dir, 'index.html')
    
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({'error': 'Internal server error'}), 500
    
    @app.errorhandler(413)
    def request_entity_too_large(error):
        return jsonify({'error': 'File too large'}), 413
    
    # Create tables
    with app.app_context():
        db.create_all()
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
