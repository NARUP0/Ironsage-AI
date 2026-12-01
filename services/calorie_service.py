from utils.helpers import lbs_to_kg, inches_to_cm


def calculate_calories(weight, height, age, gender, activity_level, goal, unit_system='metric'):
    """
    Calculate BMR, TDEE, adjusted Caloric Target, and macronutrient distributions.
    Uses Mifflin-St Jeor formula.
    
    :param weight: float, body weight
    :param height: float, body height (cm or inches)
    :param age: int, age in years
    :param gender: str, 'male', 'female'
    :param activity_level: str, 'sedentary', 'lightly_active', 'moderately_active', 'very_active'
    :param goal: str, 'loss', 'maintenance', 'gain'
    :param unit_system: str, 'metric' or 'imperial'
    :return: dict of calculated metrics
    """
    # Standardize weight to kg, height to cm
    if unit_system == 'imperial':
        weight_kg = lbs_to_kg(weight)
        height_cm = inches_to_cm(height)
    else:
        weight_kg = weight
        height_cm = height

    if weight_kg <= 0 or height_cm <= 0 or age <= 0:
        raise ValueError("Weight, height, and age must be greater than zero.")

    # Calculate BMR (Mifflin-St Jeor)
    if gender.lower() == 'male':
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    else:
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age - 161
        
    # Map activity factor
    activity_factors = {
        'sedentary': 1.2,
        'lightly_active': 1.375,
        'moderately_active': 1.55,
        'very_active': 1.725
    }
    factor = activity_factors.get(activity_level, 1.2)
    tdee = bmr * factor
    
    # Adjust for goals
    if goal == 'loss':
        caloric_target = tdee - 500
        # Prevent target from dropping below safe threshold (e.g., 1200 kcal)
        if caloric_target < 1200:
            caloric_target = 1200
        goal_text = "Caloric Deficit (Weight Loss)"
    elif goal == 'gain':
        caloric_target = tdee + 400
        goal_text = "Caloric Surplus (Muscle Gain)"
    else:
        caloric_target = tdee
        goal_text = "Caloric Maintenance"

    # Calculate Macronutrients based on targeted intake:
    # 1. Protein: 2.0g per kg of body weight
    # 2. Fats: 25% of total caloric target
    # 3. Carbohydrates: Remaining calories
    protein_g = weight_kg * 2.0
    protein_kcal = protein_g * 4
    
    fat_kcal = caloric_target * 0.25
    fat_g = fat_kcal / 9
    
    carb_kcal = caloric_target - (protein_kcal + fat_kcal)
    # Ensure carbs don't go negative in extreme calorie deficits
    if carb_kcal < 0:
        carb_kcal = 0
    carb_g = carb_kcal / 4

    return {
        'bmr': round(bmr),
        'tdee': round(tdee),
        'caloric_target': round(caloric_target),
        'goal_text': goal_text,
        'macros': {
            'protein_g': round(protein_g),
            'protein_kcal': round(protein_kcal),
            'fat_g': round(fat_g),
            'fat_kcal': round(fat_kcal),
            'carb_g': round(carb_g),
            'carb_kcal': round(carb_kcal)
        }
    }
