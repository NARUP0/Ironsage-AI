from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin, LoginManager

# Declare extensions at module level
db = SQLAlchemy()
login_manager = LoginManager()


class User(db.Model, UserMixin):
    """User account schema representing registered users."""
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    calculator_logs = db.relationship('CalculatorLog', backref='user', lazy=True, cascade='all, delete-orphan')
    chat_sessions = db.relationship('ChatSession', backref='user', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<User {self.username}>'


class CalculatorLog(db.Model):
    """Calculations history table for BMI, Calories, and Protein logs."""
    __tablename__ = 'calculator_logs'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    calc_type = db.Column(db.String(20), nullable=False)  # 'bmi', 'protein', 'calorie'
    inputs = db.Column(db.JSON, nullable=False)  # Dictionary of inputs
    outputs = db.Column(db.JSON, nullable=False)  # Dictionary of outputs
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<CalculatorLog {self.calc_type} for User {self.user_id}>'


class ChatSession(db.Model):
    """Fitness Coach conversational session containing message history."""
    __tablename__ = 'chat_sessions'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    title = db.Column(db.String(100), nullable=False, default="New Fitness Discussion")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    messages = db.relationship('ChatMessage', backref='session', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<ChatSession {self.id} for User {self.user_id}>'


class ChatMessage(db.Model):
    """Individual chat exchanges between a user and the AI coach."""
    __tablename__ = 'chat_messages'

    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.Integer, db.ForeignKey('chat_sessions.id', ondelete='CASCADE'), nullable=False)
    sender = db.Column(db.String(10), nullable=False)  # 'user' or 'ai'
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<ChatMessage {self.sender} in Session {self.session_id}>'
