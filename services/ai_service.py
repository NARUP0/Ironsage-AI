import os
from flask import current_app


def generate_coach_response(user_message, conversation_history=None):
    """
    Generate coaching advice from Groq Llama 3 or fall back to an expert local rule engine.
    
    :param user_message: str, current message from user
    :param conversation_history: list of dicts, format: [{'sender': 'user'|'ai', 'content': str}]
    :return: str, response from fitness coach
    """
    api_key = current_app.config.get('GROQ_API_KEY', '')
    
    # Assemble messages for LLM context
    messages = [
        {
            "role": "system",
            "content": (
                "You are IronSage AI, an expert fitness coach and sports nutritionist. "
                "Provide professional, encouraging, and science-based fitness, diet, and recovery advice. "
                "Keep responses structured, using bullet points for clarity. Never give medical advice; "
                "always include a disclaimer to consult professional healthcare providers for medical conditions."
            )
        }
    ]
    
    # Append history
    if conversation_history:
        for msg in conversation_history:
            role = "user" if msg['sender'] == 'user' else "assistant"
            messages.append({"role": role, "content": msg['content']})
            
    # Append current message
    messages.append({"role": "user", "content": user_message})

    # Try calling Groq API if key is present
    if api_key and not api_key.startswith("your_groq_api_key"):
        try:
            from groq import Groq
            client = Groq(api_key=api_key)
            completion = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=messages,
                temperature=0.7,
                max_tokens=800
            )
            return completion.choices[0].message.content
        except Exception as e:
            # Log error internally and fall back to local engine
            print(f"Groq API Error: {e}. Falling back to IronSage Rule Engine.")
            
    # Local Expert Rule Engine Fallback (Robust Mock Response)
    return get_local_expert_response(user_message)


def get_local_expert_response(message):
    """Fallback local rule-based response parser for fitness questions."""
    msg = message.lower()
    
    disclaimer = "\n\n*Disclaimer: IronSage recommendations are for informational purposes. Consult a physician before starting any diet or exercise program.*"
    
    # 1. Check if a local RAG context was injected
    rag_title = None
    rag_content = None
    if "[rag system context info:" in msg:
        try:
            start_marker = "[rag system context info:"
            start_idx = msg.find(start_marker) + len(start_marker)
            end_idx = msg.rfind("]")
            if end_idx > start_idx:
                rag_content = message[start_idx:end_idx].strip()
                from services.rag_service import FITNESS_KNOWLEDGE_CORPUS
                for doc in FITNESS_KNOWLEDGE_CORPUS:
                    if doc['content'][:30].lower() in rag_content.lower():
                        rag_title = doc['title']
                        break
                if not rag_title:
                    rag_title = "Verified Fitness Advice"
        except Exception as e:
            print(f"Error parsing local RAG content: {e}")

    # 2. Check general keywords to build the primary response
    response_body = ""
    
    if "bmi" in msg or ("weight" in msg and "ideal" in msg):
        response_body = (
            "### IronSage Weight Management Insights\n\n"
            "Body Mass Index (BMI) is a starting indicator for weight status, but it doesn't differentiate between muscle and body fat. For a complete assessment:\n"
            "- **Body Composition**: Muscle is denser than fat. Athletic individuals may score high on BMI while maintaining low body fat.\n"
            "- **Target Range**: Maintain a balanced calorie deficit for fat loss or a surplus for muscle gain.\n"
            "- **Tip**: Track waist measurements and strength gains in the gym rather than focusing solely on the scale."
        )
    elif "protein" in msg or "macro" in msg or "supplements" in msg:
        response_body = (
            "### IronSage Protein & Nutrition Strategy\n\n"
            "Protein is critical for rebuilding muscle tissue and aiding recovery. Here are key targets:\n"
            "- **Daily Target**: Aim for 1.6g to 2.2g of protein per kilogram of bodyweight, depending on active output.\n"
            "- **Distribution**: Distribute protein intake across 3-5 meals (25-40g per meal) to maximize muscle protein synthesis.\n"
            "- **Sources**: Prioritize lean meats, fish, eggs, tofu, tempeh, lentils, and high-quality whey or plant-based protein powders."
        )
    elif "workout" in msg or "exercise" in msg or "routine" in msg or "split" in msg:
        response_body = (
            "### IronSage Workout Planning Blueprint\n\n"
            "A structured training plan is key to building strength and conditioning. Consider these rules:\n"
            "- **Progressive Overload**: Gradually increase weight, reps, or volume over time to stimulate muscle adaptation.\n"
            "- **Weekly Splits**: A 3-day full body split or 4-day Upper/Lower split works best for general hypertrophy and strength.\n"
            "- **Recovery**: Sleep 7-9 hours per night and include at least 1-2 rest days per week to allow muscle groups to heal."
        )
    elif "calorie" in msg or "diet" in msg or "eat" in msg or "lose fat" in msg:
        response_body = (
            "### IronSage Energy Balance Principles\n\n"
            "To successfully alter body composition, you must manage daily caloric energy:\n"
            "- **For Fat Loss**: Achieve a consistent daily deficit of 300 to 500 calories below your TDEE.\n"
            "- **For Muscle Gain**: Target a lean surplus of 200 to 400 calories above your maintenance level.\n"
            "- **Quality**: Balance macro targets (30% Protein, 45% Carbs, 25% Fats) and prioritize whole, unprocessed foods."
        )
        
    # 3. Assemble response using rule matches and/or RAG context
    if response_body:
        # If we matched a keyword AND have RAG context, append the RAG context as an additional insight
        if rag_content:
            return (
                f"{response_body}\n\n"
                f"#### Scientific Context: {rag_title}\n"
                f"*{rag_content}*\n\n"
                f"*(Notice: Groq API Key is unconfigured or unreachable. Displaying local guidelines and matching RAG context.)*"
                + disclaimer
            )
        else:
            return (
                f"{response_body}\n\n"
                f"*(Notice: Groq API Key is unconfigured or unreachable. Displaying local guidelines.)*"
                + disclaimer
            )
    else:
        # No specific keyword matched, so check if we can output RAG content directly
        if rag_content:
            return (
                f"### {rag_title}\n\n"
                f"{rag_content}\n\n"
                f"*(Notice: Groq API Key is unconfigured or unreachable. Locally retrieved RAG knowledge was used for this response.)*"
                + disclaimer
            )
        else:
            # Fall back to default coaching portal welcome message
            return (
                "### Welcome to IronSage Coaching Portal\n\n"
                "I'm your AI fitness intelligence coach. You can ask me about:\n"
                "1. **Custom Workout Routing**: How to split and scale exercises.\n"
                "2. **Dietary Macros**: Calculating protein target and carb cycles.\n"
                "3. **Metabolic Metrics**: Understanding BMR, TDEE, and calorie tracking.\n\n"
                "*(Notice: Groq API Key is currently unconfigured or unreachable. Using the local expert rule system for response generation.)*"
                + disclaimer
            )
