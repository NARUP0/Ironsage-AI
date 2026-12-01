import os
# pyrefly: ignore [missing-import]
from flask import Flask, render_template
from config import config_by_name
from models.database import db, login_manager


def create_app(config_name=None):
    """Application factory for IronSage AI."""
    app = Flask(__name__)
    
    # Load configuration
    if not config_name:
        config_name = os.environ.get('FLASK_ENV', 'development')
    app.config.from_object(config_by_name.get(config_name, config_by_name['default']))
    
    # Initialize extensions
    db.init_app(app)
    
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message_category = 'warning'
    
    # Register Blueprints
    from routes.home import home_bp
    from routes.auth import auth_bp
    from routes.bmi import bmi_bp
    from routes.protein import protein_bp
    from routes.calories import calories_bp
    from routes.workout import workout_bp
    from routes.nutrition import nutrition_bp
    from routes.ai import ai_bp
    
    app.register_blueprint(home_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(bmi_bp, url_prefix='/bmi')
    app.register_blueprint(protein_bp, url_prefix='/protein')
    app.register_blueprint(calories_bp, url_prefix='/calories')
    app.register_blueprint(workout_bp, url_prefix='/workout')
    app.register_blueprint(nutrition_bp, url_prefix='/nutrition')
    app.register_blueprint(ai_bp, url_prefix='/ai')
    
    # Register Error Handlers
    @app.errorhandler(404)
    def page_not_found(error):
        return render_template('404.html'), 404
        
    # User loader for Flask-Login
    from models.database import User
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
        
    # Create DB schemas if not exists
    with app.app_context():
        # Ensure database directory exists
        os.makedirs(app.config['DB_DIR'], exist_ok=True)
        db.create_all()
        
    return app


if __name__ == '__main__':
    app = create_app()
    # Explicitly run local server in debug mode as configured
    app.run(host='127.0.0.1', port=5000, debug=True)
