from flask import Blueprint, render_template, request, flash
from flask_login import current_user

from models.database import db, CalculatorLog
from services.bmi_service import calculate_bmi
from utils.validators import validate_float

bmi_bp = Blueprint('bmi', __name__)


@bmi_bp.route('/', methods=['GET', 'POST'])
def index():
    """Handle BMI calculations and database logs."""
    results = None
    inputs = {}
    
    if request.method == 'POST':
        weight_raw = request.form.get('weight', '')
        height_raw = request.form.get('height', '')
        unit_system = request.form.get('unit_system', 'metric')
        
        # Validations
        valid_w, weight = validate_float(weight_raw, min_val=5.0, max_val=500.0)
        valid_h, height = validate_float(height_raw, min_val=20.0, max_val=300.0)
        
        inputs = {
            'weight': weight_raw,
            'height': height_raw,
            'unit_system': unit_system
        }
        
        if not valid_w:
            flash(f"Weight validation failed: {weight}", "danger")
        elif not valid_h:
            flash(f"Height validation failed: {height}", "danger")
        else:
            try:
                results = calculate_bmi(weight, height, unit_system)
                
                # Save log if user is logged in
                if current_user.is_authenticated:
                    log = CalculatorLog(
                        user_id=current_user.id,
                        calc_type='bmi',
                        inputs=inputs,
                        outputs=results
                    )
                    db.session.add(log)
                    db.session.commit()
                    flash("Calculation computed and logged to your dashboard.", "success")
                else:
                    flash("Calculation computed successfully. Log in to save it!", "info")
                    
            except Exception as e:
                db.session.rollback()
                flash(f"An error occurred: {str(e)}", "danger")

    return render_template('bmi.html', results=results, inputs=inputs)
