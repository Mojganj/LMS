"""
AI endpoints for chat, recommendations, and content generation
"""

from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from fastapi.responses import StreamingResponse
from typing import List, Dict, Any, Optional
import json
import asyncio
from datetime import datetime

from app.core.database import get_db
from app.core.auth import get_current_user
from app.models.user import User
from app.models.ai_interaction import AIInteraction, AIRecommendation, AIContentGeneration
from app.services.ai_service import ai_service
from app.schemas.ai import (
    ChatRequest, ChatResponse, RecommendationRequest, 
    ContentGenerationRequest, LearningPathRequest,
    ProgressAnalysisRequest
)
from sqlalchemy.orm import Session
import structlog

logger = structlog.get_logger(__name__)
router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat_with_ai(
    request: ChatRequest,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Chat with AI assistant"""
    try:
        start_time = datetime.now()
        
        # Prepare user context
        user_context = {
            "user_role": current_user.role.value,
            "user_id": str(current_user.id),
            "organization_id": str(current_user.organization_id) if current_user.organization_id else None,
            "preferences": current_user.preferences or {},
            "learning_goals": current_user.preferences.get("learning_goals", []) if current_user.preferences else []
        }
        
        # Add course context if provided
        if request.course_id:
            user_context["course_context"] = f"Course ID: {request.course_id}"
        
        # Generate AI response
        messages = [{"role": "user", "content": request.message}]
        response = await ai_service.chat_completion(
            messages=messages,
            model=request.model or "gpt-4",
            temperature=request.temperature or 0.7,
            max_tokens=request.max_tokens or 1000,
            user_context=user_context
        )
        
        # Calculate response time
        response_time = (datetime.now() - start_time).total_seconds()
        
        # Store interaction in background
        background_tasks.add_task(
            store_ai_interaction,
            db=db,
            user_id=current_user.id,
            course_id=request.course_id,
            session_id=request.session_id,
            user_message=request.message,
            ai_response=response["content"],
            context=user_context,
            metadata=request.metadata or {},
            tokens_used=response["usage"].get("total_tokens", 0),
            model_used=request.model or "gpt-4",
            response_time=response_time
        )
        
        return ChatResponse(
            response=response["content"],
            session_id=request.session_id,
            model=request.model or "gpt-4",
            usage=response["usage"],
            response_time=response_time
        )
        
    except Exception as e:
        logger.error("Chat failed", error=str(e), user_id=current_user.id)
        raise HTTPException(status_code=500, detail="Chat failed")


@router.post("/recommendations")
async def get_recommendations(
    request: RecommendationRequest,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get AI-powered recommendations"""
    try:
        # Get user's completed courses and preferences
        user_preferences = current_user.preferences or {}
        completed_courses = []  # TODO: Get from enrollments
        
        # Generate recommendations
        recommendations = await ai_service.generate_course_recommendations(
            user_id=str(current_user.id),
            user_preferences=user_preferences,
            completed_courses=completed_courses,
            limit=request.limit or 10
        )
        
        # Store recommendations in background
        for rec in recommendations:
            background_tasks.add_task(
                store_recommendation,
                db=db,
                user_id=current_user.id,
                recommendation_type=request.type or "course",
                recommendation_data=rec,
                confidence_score=rec.get("confidence", 0.8)
            )
        
        return {"recommendations": recommendations}
        
    except Exception as e:
        logger.error("Recommendations failed", error=str(e), user_id=current_user.id)
        raise HTTPException(status_code=500, detail="Recommendations failed")


@router.post("/rag-query")
async def rag_query(
    query: str,
    course_id: Optional[str] = None,
    limit: int = 5,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Query knowledge base using RAG"""
    try:
        result = await ai_service.rag_query(
            query=query,
            user_id=str(current_user.id),
            course_id=course_id,
            limit=limit
        )
        
        return result
        
    except Exception as e:
        logger.error("RAG query failed", error=str(e), user_id=current_user.id)
        raise HTTPException(status_code=500, detail="RAG query failed")


@router.post("/generate-content")
async def generate_content(
    request: ContentGenerationRequest,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Generate educational content using AI"""
    try:
        # Generate content
        result = await ai_service.generate_content(
            content_type=request.content_type,
            topic=request.topic,
            level=request.level,
            requirements=request.requirements or {}
        )
        
        # Store generation in background
        background_tasks.add_task(
            store_content_generation,
            db=db,
            user_id=current_user.id,
            content_type=request.content_type,
            prompt=request.prompt,
            generated_content=result["content"],
            model_used=request.model or "gpt-4",
            tokens_used=0  # TODO: Calculate actual tokens
        )
        
        return result
        
    except Exception as e:
        logger.error("Content generation failed", error=str(e), user_id=current_user.id)
        raise HTTPException(status_code=500, detail="Content generation failed")


@router.post("/learning-path")
async def generate_learning_path(
    request: LearningPathRequest,
    current_user: User = Depends(get_current_user)
):
    """Generate personalized learning path"""
    try:
        learning_path = await ai_service.generate_learning_path(
            user_goals=request.goals,
            current_skills=request.current_skills,
            target_skills=request.target_skills
        )
        
        return {"learning_path": learning_path}
        
    except Exception as e:
        logger.error("Learning path generation failed", error=str(e), user_id=current_user.id)
        raise HTTPException(status_code=500, detail="Learning path generation failed")


@router.post("/analyze-progress")
async def analyze_learning_progress(
    request: ProgressAnalysisRequest,
    current_user: User = Depends(get_current_user)
):
    """Analyze user's learning progress"""
    try:
        analysis = await ai_service.analyze_learning_progress(
            user_id=str(current_user.id),
            course_progress=request.course_progress,
            quiz_scores=request.quiz_scores,
            time_spent=request.time_spent
        )
        
        return {"analysis": analysis}
        
    except Exception as e:
        logger.error("Progress analysis failed", error=str(e), user_id=current_user.id)
        raise HTTPException(status_code=500, detail="Progress analysis failed")


@router.post("/create-quiz")
async def create_quiz_questions(
    lesson_content: str,
    difficulty: str = "medium",
    question_count: int = 5,
    question_types: List[str] = ["multiple_choice", "true_false"],
    current_user: User = Depends(get_current_user)
):
    """Generate quiz questions from lesson content"""
    try:
        questions = await ai_service.create_quiz_questions(
            lesson_content=lesson_content,
            difficulty=difficulty,
            question_count=question_count,
            question_types=question_types
        )
        
        return {"questions": questions}
        
    except Exception as e:
        logger.error("Quiz generation failed", error=str(e), user_id=current_user.id)
        raise HTTPException(status_code=500, detail="Quiz generation failed")


@router.post("/summarize")
async def summarize_content(
    content: str,
    summary_type: str = "key_points",
    current_user: User = Depends(get_current_user)
):
    """Summarize content using AI"""
    try:
        summary = await ai_service.summarize_content(
            content=content,
            summary_type=summary_type
        )
        
        return summary
        
    except Exception as e:
        logger.error("Content summarization failed", error=str(e), user_id=current_user.id)
        raise HTTPException(status_code=500, detail="Content summarization failed")


@router.get("/interactions")
async def get_ai_interactions(
    limit: int = 20,
    offset: int = 0,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user's AI interaction history"""
    interactions = db.query(AIInteraction).filter(
        AIInteraction.user_id == current_user.id
    ).order_by(AIInteraction.created_at.desc()).offset(offset).limit(limit).all()
    
    return {"interactions": interactions}


@router.get("/recommendations/history")
async def get_recommendation_history(
    limit: int = 20,
    offset: int = 0,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user's recommendation history"""
    recommendations = db.query(AIRecommendation).filter(
        AIRecommendation.user_id == current_user.id
    ).order_by(AIRecommendation.created_at.desc()).offset(offset).limit(limit).all()
    
    return {"recommendations": recommendations}


@router.post("/recommendations/{recommendation_id}/feedback")
async def submit_recommendation_feedback(
    recommendation_id: str,
    feedback_score: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Submit feedback for a recommendation"""
    recommendation = db.query(AIRecommendation).filter(
        AIRecommendation.id == recommendation_id,
        AIRecommendation.user_id == current_user.id
    ).first()
    
    if not recommendation:
        raise HTTPException(status_code=404, detail="Recommendation not found")
    
    recommendation.feedback_score = feedback_score
    db.commit()
    
    return {"message": "Feedback submitted successfully"}


# Background task functions
async def store_ai_interaction(
    db: Session,
    user_id: str,
    course_id: Optional[str],
    session_id: str,
    user_message: str,
    ai_response: str,
    context: Dict[str, Any],
    metadata: Dict[str, Any],
    tokens_used: int,
    model_used: str,
    response_time: float
):
    """Store AI interaction in database"""
    try:
        interaction = AIInteraction(
            user_id=user_id,
            course_id=course_id,
            session_id=session_id,
            interaction_type="chat",
            user_message=user_message,
            ai_response=ai_response,
            context=context,
            metadata=metadata,
            tokens_used=tokens_used,
            model_used=model_used,
            response_time=response_time
        )
        
        db.add(interaction)
        db.commit()
        
    except Exception as e:
        logger.error("Failed to store AI interaction", error=str(e))
        db.rollback()


async def store_recommendation(
    db: Session,
    user_id: str,
    recommendation_type: str,
    recommendation_data: Dict[str, Any],
    confidence_score: float
):
    """Store recommendation in database"""
    try:
        recommendation = AIRecommendation(
            user_id=user_id,
            recommendation_type=recommendation_type,
            recommendation_data=recommendation_data,
            confidence_score=confidence_score
        )
        
        db.add(recommendation)
        db.commit()
        
    except Exception as e:
        logger.error("Failed to store recommendation", error=str(e))
        db.rollback()


async def store_content_generation(
    db: Session,
    user_id: str,
    content_type: str,
    prompt: str,
    generated_content: str,
    model_used: str,
    tokens_used: int
):
    """Store content generation in database"""
    try:
        generation = AIContentGeneration(
            user_id=user_id,
            content_type=content_type,
            prompt=prompt,
            generated_content=generated_content,
            model_used=model_used,
            tokens_used=tokens_used
        )
        
        db.add(generation)
        db.commit()
        
    except Exception as e:
        logger.error("Failed to store content generation", error=str(e))
        db.rollback()






