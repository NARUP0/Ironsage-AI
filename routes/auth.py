from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash

from models.database import db, User, CalculatorLog
from utils.validators import validate_email, validate_username, validate_password

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """Register a new user account with validations."""
    if current_user.is_authenticated:
        return redirect(url_for('auth.dashboard'))
        
    if request.method == 'POST':
        username_raw = request.form.get('username', '')
        email_raw = request.form.get('email', '')
        password_raw = request.form.get('password', '')
        
        # Validations
        valid_u, username = validate_username(username_raw)
        valid_e, email = validate_email(email_raw)
        valid_p, password = validate_password(password_raw)
        
        if not valid_u:
            flash(username, 'danger')
            return render_template('register.html')
        if not valid_e:
            flash(email, 'danger')
            return render_template('register.html')
        if not valid_p:
            flash(password, 'danger')
            return render_template('register.html')
            
        # Check existing user
        if User.query.filter_by(username=username).first():
            flash('Username is already taken.', 'danger')
            return render_template('register.html')
            
        if User.query.filter_by(email=email).first():
            flash('Email address is already registered.', 'danger')
            return render_template('register.html')
            
        # Create User
        password_hash = generate_password_hash(password)
        new_user = User(username=username, email=email, password_hash=password_hash)
        
        try:
            db.session.add(new_user)
            db.session.commit()
            login_user(new_user)
            flash('Account created successfully! Welcome to IronSage AI.', 'success')
            return redirect(url_for('auth.dashboard'))
        except Exception as e:
            db.session.rollback()
            flash('An error occurred during account creation. Please try again.', 'danger')
            print(f"Registration Error: {e}")
            
    return render_template('register.html')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Authenticate registered users."""
    if current_user.is_authenticated:
        return redirect(url_for('auth.dashboard'))
        
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        if not username or not password:
            flash('Both username and password are required.', 'danger')
            return render_template('login.html')
            
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            flash(f'Welcome back, {user.username}!', 'success')
            return redirect(url_for('auth.dashboard'))
        else:
            flash('Invalid username or password.', 'danger')
            
    return render_template('login.html')


@auth_bp.route('/logout')
@login_required
def logout():
    """Sign out the current user session."""
    logout_user()
    flash('You have logged out successfully.', 'info')
    return redirect(url_for('home.index'))


@auth_bp.route('/dashboard')
@login_required
def dashboard():
    """Display user metabolic stats and calculator history logs."""
    # Retrieve user calculation history sorted by newest
    logs = CalculatorLog.query.filter_by(user_id=current_user.id).order_by(CalculatorLog.created_at.desc()).all()
    
    # Organize logs for dashboard display
    bmi_logs = [log for log in logs if log.calc_type == 'bmi']
    protein_logs = [log for log in logs if log.calc_type == 'protein']
    calorie_logs = [log for log in logs if log.calc_type == 'calorie']
    
    return render_template(
        'dashboard.html',
        bmi_logs=bmi_logs,
        protein_logs=protein_logs,
        calorie_logs=calorie_logs
    )
