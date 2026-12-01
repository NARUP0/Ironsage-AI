from flask import Blueprint, render_template, request, flash

nutrition_bp = Blueprint('nutrition', __name__)


@nutrition_bp.route('/', methods=['GET', 'POST'])
def index():
    """Generate dietary strategies and food options based on goals."""
    plan = None
    inputs = {}
    
    if request.method == 'POST':
        goal = request.form.get('goal', 'maintenance')
        preference = request.form.get('preference', 'standard')
        
        inputs = {
            'goal': goal,
            'preference': preference
        }
        
        # Hardcore rule engine to generate full nutrition plans:
        # Prevent placeholder code by populating detailed structures.
        meals = []
        if preference == 'standard':
            meals = [
                {"name": "Meal 1: Breakfast", "options": "Scrambled eggs (3), spinach, whole-wheat toast (2 slices), half avocado."},
                {"name": "Meal 2: Lunch", "options": "Grilled chicken breast (150g), brown rice (150g), mixed broccoli and carrots, olive oil dressing."},
                {"name": "Meal 3: Mid-Day Snack", "options": "Greek yogurt (200g) with raw almonds (30g) and mixed blueberries."},
                {"name": "Meal 4: Dinner", "options": "Baked salmon filet (180g), baked sweet potato (120g), asparagus spears."}
            ]
        elif preference == 'vegetarian':
            meals = [
                {"name": "Meal 1: Breakfast", "options": "Oatmeal with whey protein (1 scoop), sliced banana, chia seeds (1 tbsp)."},
                {"name": "Meal 2: Lunch", "options": "Baked tofu cubes (150g), quinoa (150g), roasted zucchini, bell peppers, tahini sauce."},
                {"name": "Meal 3: Mid-Day Snack", "options": "Cottage cheese (200g) or plant protein shake, with pumpkin seeds (30g)."},
                {"name": "Meal 4: Dinner", "options": "Lentil penne pasta (100g raw) with marinara sauce, nutritional yeast, and large green salad."}
            ]
        elif preference == 'vegan':
            meals = [
                {"name": "Meal 1: Breakfast", "options": "Tofu scramble (200g firm tofu) with nutritional yeast, spinach, tomatoes, and sourdough bread."},
                {"name": "Meal 2: Lunch", "options": "Tempeh strips (150g), brown rice (150g), steamed broccoli, avocado slices, sesame seeds."},
                {"name": "Meal 3: Mid-Day Snack", "options": "Vegan protein shake, peanut butter (2 tbsp), rice cakes (2)."},
                {"name": "Meal 4: Dinner", "options": "Black bean and sweet potato chili bowl with quinoa and mixed greens."}
            ]
        elif preference == 'keto':
            meals = [
                {"name": "Meal 1: Breakfast", "options": "Bacon (3 strips), eggs (3) fried in butter, sliced avocado with sea salt."},
                {"name": "Meal 2: Lunch", "options": "Tuna salad mixed with heavy mayonnaise, celery sticks, and walnuts."},
                {"name": "Meal 3: Mid-Day Snack", "options": "Macadamia nuts (50g) and high-fat string cheese (2)."},
                {"name": "Meal 4: Dinner", "options": "Ribeye steak (200g) with garlic butter sauce, sautéed spinach."}
            ]
            
        if goal == 'loss':
            distribution = "High Protein / Moderate Fat / Low Carb to optimize fat oxidation and minimize hunger."
            ratio = "40% Protein | 25% Fat | 35% Carbohydrates"
        elif goal == 'gain':
            distribution = "Moderate Protein / Moderate Fat / High Carb to fuel glycogen stores and cellular recovery."
            ratio = "30% Protein | 25% Fat | 45% Carbohydrates"
        else:
            distribution = "Balanced distribution focusing on sustained athletic performance."
            ratio = "30% Protein | 30% Fat | 40% Carbohydrates"
            
        plan = {
            'goal_title': goal.upper(),
            'pref_title': preference.capitalize(),
            'distribution': distribution,
            'ratio': ratio,
            'meals': meals
        }
        flash("Nutrition layout generated successfully!", "success")
        
    return render_template('nutrition.html', plan=plan, inputs=inputs)
