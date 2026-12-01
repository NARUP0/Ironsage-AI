from utils.helpers import lbs_to_kg, cm_to_meters, inches_to_cm


def calculate_bmi(weight, height, unit_system='metric'):
    """
    Calculate BMI and return structured health insights.
    
    :param weight: float, weight in kg (metric) or lbs (imperial)
    :param height: float, height in cm (metric) or inches (imperial)
    :param unit_system: str, 'metric' or 'imperial'
    :return: dict containing bmi, category, healthy_range, and advice
    """
    # Convert imperial values to metric for uniform computation
    if unit_system == 'imperial':
        weight_kg = lbs_to_kg(weight)
        height_cm = inches_to_cm(height)
    else:
        weight_kg = weight
        height_cm = height

    height_m = cm_to_meters(height_cm)
    
    if height_m <= 0:
        raise ValueError("Height must be greater than zero.")
    if weight_kg <= 0:
        raise ValueError("Weight must be greater than zero.")
        
    bmi = weight_kg / (height_m ** 2)
    
    # Calculate target weight range for BMI 18.5 to 24.9
    min_healthy_weight = 18.5 * (height_m ** 2)
    max_healthy_weight = 24.9 * (height_m ** 2)
    
    if unit_system == 'imperial':
        # Convert weight back to lbs for feedback if using imperial
        from utils.helpers import kg_to_lbs
        min_healthy_weight = kg_to_lbs(min_healthy_weight)
        max_healthy_weight = kg_to_lbs(max_healthy_weight)
        weight_unit = 'lbs'
    else:
        weight_unit = 'kg'

    # Determine category and specific guidelines
    if bmi < 18.5:
        category = "Underweight"
        advice = "Focus on nutrient-dense meals and progressive resistance training to gain healthy muscle mass."
        color_class = "info"
    elif 18.5 <= bmi < 25:
        category = "Normal Weight"
        advice = "Great job! Maintain your current balanced lifestyle, focusing on athletic performance and cardiovascular health."
        color_class = "success"
    elif 25 <= bmi < 30:
        category = "Overweight"
        advice = "Incorporate structured aerobic exercises alongside a slight caloric deficit and protein intake to preserve lean muscle."
        color_class = "warning"
    else:
        category = "Obese"
        advice = "Consider speaking with a healthcare professional or coach to develop a sustainable weight loss plan involving diet and moderate exercise."
        color_class = "danger"

    return {
        'bmi': round(bmi, 1),
        'category': category,
        'color_class': color_class,
        'min_healthy_weight': round(min_healthy_weight, 1),
        'max_healthy_weight': round(max_healthy_weight, 1),
        'weight_unit': weight_unit,
        'advice': advice
    }
