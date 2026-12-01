from utils.helpers import lbs_to_kg


def calculate_protein(weight, goal, activity_level, unit_system='metric'):
    """
    Calculate daily protein requirements based on fitness goals and physical activity.
    
    :param weight: float, body weight
    :param goal: str, 'loss', 'maintenance', 'gain'
    :param activity_level: str, 'sedentary', 'moderate', 'active'
    :param unit_system: str, 'metric' or 'imperial'
    :return: dict containing targets, recommended range, and coaching text
    """
    # Convert weight to kg
    if unit_system == 'imperial':
        weight_kg = lbs_to_kg(weight)
    else:
        weight_kg = weight
        
    if weight_kg <= 0:
        raise ValueError("Weight must be greater than zero.")

    # Determine multiplier (g per kg of body weight) based on goal and activity
    if goal == 'loss':
        if activity_level == 'sedentary':
            multiplier = 1.6
        elif activity_level == 'moderate':
            multiplier = 1.9
        else:  # active
            multiplier = 2.2
        advice = "A higher protein ratio helps preserve lean mass and promotes satiety during calorie restrictions."
    elif goal == 'gain':
        if activity_level == 'sedentary':
            multiplier = 1.6
        elif activity_level == 'moderate':
            multiplier = 1.8
        else:  # active
            multiplier = 2.0
        advice = "Optimal protein facilitates muscle protein synthesis and hyper-recovery when paired with heavy resistance exercises."
    else:  # maintenance
        if activity_level == 'sedentary':
            multiplier = 1.0
        elif activity_level == 'moderate':
            multiplier = 1.4
        else:  # active
            multiplier = 1.8
        advice = "Steady protein levels support body recomposition and overall cellular health."

    protein_target = weight_kg * multiplier
    
    # Calculate a range of +/- 10%
    protein_min = protein_target * 0.9
    protein_max = protein_target * 1.1
    
    return {
        'protein_target_g': round(protein_target),
        'protein_min_g': round(protein_min),
        'protein_max_g': round(protein_max),
        'multiplier_used': multiplier,
        'advice': advice,
        'activity': activity_level,
        'goal': goal
    }
