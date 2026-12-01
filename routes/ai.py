from flask import Blueprint, render_template, request, jsonify, flash, redirect, url_for
from flask_login import login_required, current_user

from models.database import db, ChatSession, ChatMessage
from services.ai_service import generate_coach_response
from services.rag_service import retrieve_relevant_context

ai_bp = Blueprint('ai', __name__)


@ai_bp.route('/', methods=['GET'])
@login_required
def index():
    """Render the main AI coach chat interface, loading user sessions."""
    # Fetch user sessions or create a default session if none exists
    sessions = ChatSession.query.filter_by(user_id=current_user.id).order_by(ChatSession.created_at.desc()).all()
    
    if not sessions:
        try:
            default_session = ChatSession(user_id=current_user.id, title="Initial Consultation")
            db.session.add(default_session)
            db.session.commit()
            sessions = [default_session]
        except Exception as e:
            db.session.rollback()
            flash("Error initializing AI Coach session.", "danger")
            return redirect(url_for('auth.dashboard'))
            
    # Load messages from the most recent session
    active_session = sessions[0]
    messages = ChatMessage.query.filter_by(session_id=active_session.id).order_by(ChatMessage.created_at.asc()).all()
    
    return render_template(
        'ai_chat.html',
        sessions=sessions,
        active_session=active_session,
        messages=messages
    )


@ai_bp.route('/send', methods=['POST'])
@login_required
def send_message():
    """Receive messages from AJAX, search RAG, and generate AI responses."""
    data = request.get_json() or {}
    message_content = data.get('message', '').strip()
    session_id = data.get('session_id')
    
    if not message_content:
        return jsonify({'error': 'Message cannot be empty.'}), 400
        
    session = ChatSession.query.filter_by(id=session_id, user_id=current_user.id).first()
    if not session:
        return jsonify({'error': 'Invalid chat session.'}), 404
        
    try:
        # 1. Save user message to database
        user_message = ChatMessage(session_id=session.id, sender='user', content=message_content)
        db.session.add(user_message)
        
        # 2. Retrieve context from local RAG service
        rag_context = retrieve_relevant_context(message_content, top_n=1)
        augmented_message = message_content
        if rag_context:
            context_string = f"\n\n[RAG System Context Info: {rag_context[0]['content']}]"
            augmented_message += context_string
            
        # 3. Retrieve recent history for conversational continuity
        past_records = ChatMessage.query.filter_by(session_id=session.id).order_by(ChatMessage.created_at.desc()).limit(8).all()
        history = [{'sender': m.sender, 'content': m.content} for m in reversed(past_records)]
        
        # 4. Generate coach response using ai_service
        coach_reply = generate_coach_response(augmented_message, conversation_history=history)
        
        # 5. Save AI response to database
        ai_message = ChatMessage(session_id=session.id, sender='ai', content=coach_reply)
        db.session.add(ai_message)
        db.session.commit()
        
        return jsonify({
            'user_message': message_content,
            'coach_response': coach_reply
        })
        
    except Exception as e:
        db.session.rollback()
        print(f"Chat Error: {e}")
        return jsonify({'error': 'Internal server error processing message.'}), 500


@ai_bp.route('/session/new', methods=['POST'])
@login_required
def create_session():
    """Create a new, separate conversation session with the coach."""
    try:
        title = request.form.get('title', '').strip() or "New Discussion"
        new_sess = ChatSession(user_id=current_user.id, title=title)
        db.session.add(new_sess)
        db.session.commit()
        flash(f"New session '{title}' created.", "success")
    except Exception as e:
        db.session.rollback()
        flash("Error creating session.", "danger")
        
    return redirect(url_for('ai.index'))
