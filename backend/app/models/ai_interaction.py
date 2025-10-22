"""
AI interaction models for tracking AI conversations and recommendations
"""

from sqlalchemy import Column, String, DateTime, Text, JSON, ForeignKey, Boolean, Float
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid

from app.core.database import Base


class AIInteraction(Base):
    """AI interaction model for tracking conversations"""
    __tablename__ = "ai_interactions"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    course_id = Column(UUID(as_uuid=True), ForeignKey("courses.id"), nullable=True)
    session_id = Column(String(255), nullable=False, index=True)
    interaction_type = Column(String(50), nullable=False)  # chat, recommendation, content_generation
    user_message = Column(Text, nullable=True)
    ai_response = Column(Text, nullable=True)
    context = Column(JSON, default=dict)
    metadata = Column(JSON, default=dict)
    tokens_used = Column(Integer, default=0)
    cost = Column(Float, default=0.0)
    model_used = Column(String(100), nullable=True)
    response_time = Column(Float, default=0.0)  # in seconds
    is_successful = Column(Boolean, default=True)
    error_message = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User", back_populates="ai_interactions")
    course = relationship("Course", back_populates="ai_interactions")
    
    def __repr__(self):
        return f"<AIInteraction(id={self.id}, user_id={self.user_id}, type={self.interaction_type})>"


class AIRecommendation(Base):
    """AI recommendation model"""
    __tablename__ = "ai_recommendations"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    recommendation_type = Column(String(50), nullable=False)  # course, content, learning_path
    recommended_item_id = Column(UUID(as_uuid=True), nullable=True)  # ID of recommended item
    recommendation_data = Column(JSON, nullable=False)
    confidence_score = Column(Float, default=0.0)
    reasoning = Column(Text, nullable=True)
    is_clicked = Column(Boolean, default=False)
    is_accepted = Column(Boolean, default=False)
    feedback_score = Column(Integer, nullable=True)  # 1-5 rating
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    user = relationship("User")
    
    def __repr__(self):
        return f"<AIRecommendation(id={self.id}, user_id={self.user_id}, type={self.recommendation_type})>"


class AIKnowledgeBase(Base):
    """AI knowledge base for RAG"""
    __tablename__ = "ai_knowledge_base"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    content_type = Column(String(50), nullable=False)  # course, lesson, document, faq
    source_id = Column(UUID(as_uuid=True), nullable=True)  # ID of source content
    source_type = Column(String(50), nullable=True)
    embedding = Column(JSON, nullable=True)  # Vector embedding
    metadata = Column(JSON, default=dict)
    tags = Column(JSON, default=list)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    def __repr__(self):
        return f"<AIKnowledgeBase(id={self.id}, title={self.title}, type={self.content_type})>"


class AIContentGeneration(Base):
    """AI content generation tracking"""
    __tablename__ = "ai_content_generation"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    content_type = Column(String(50), nullable=False)  # lesson, quiz, assignment, summary
    prompt = Column(Text, nullable=False)
    generated_content = Column(Text, nullable=False)
    model_used = Column(String(100), nullable=False)
    tokens_used = Column(Integer, default=0)
    cost = Column(Float, default=0.0)
    quality_score = Column(Float, nullable=True)
    user_feedback = Column(Integer, nullable=True)  # 1-5 rating
    is_used = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User")
    
    def __repr__(self):
        return f"<AIContentGeneration(id={self.id}, user_id={self.user_id}, type={self.content_type})>"


class AIAnalytics(Base):
    """AI analytics and metrics"""
    __tablename__ = "ai_analytics"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    metric_name = Column(String(100), nullable=False)
    metric_value = Column(Float, nullable=False)
    metric_type = Column(String(50), nullable=False)  # counter, gauge, histogram
    dimensions = Column(JSON, default=dict)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<AIAnalytics(id={self.id}, metric={self.metric_name}, value={self.metric_value})>"






