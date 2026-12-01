from flask import Blueprint, render_template, request, flash
from flask_login import current_user

from models.database import db, CalculatorLog
from services.protein_service import calculate_protein
from utils.validators import validate_float

protein_bp = Blueprint('protein', __name__)


@protein_bp.route('/', methods=['GET', 'POST'])
def index():
    """Handle Protein Requirement calculations and database logs."""
    results = None
    inputs = {}
    
    if request.method == 'POST':
        weight_raw = request.form.get('weight', '')
        goal = request.form.get('goal', 'maintenance')
        activity_level = request.form.get('activity_level', 'moderate')
        unit_system = request.form.get('unit_system', 'metric')
        
        # Validations
        valid_w, weight = validate_float(weight_raw, min_val=5.0, max_val=500.0)
        
        inputs = {
            'weight': weight_raw,
            'goal': goal,
            'activity_level': activity_level,
            'unit_system': unit_system
        }
        
        if not valid_w:
            flash(f"Weight validation failed: {weight}", "danger")
        else:
            try:
                results = calculate_protein(weight, goal, activity_level, unit_system)
                
                # Save log if user is logged in
                if current_user.is_authenticated:
                    log = CalculatorLog(
                        user_id=current_user.id,
                        calc_type='protein',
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

    return render_template('protein.html', results=results, inputs=inputs)
