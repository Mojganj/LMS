"""
Course and lesson models
"""

from sqlalchemy import Column, String, Boolean, DateTime, Text, JSON, ForeignKey, Enum, Integer, Float, Numeric
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
import enum

from app.core.database import Base


class CourseLevel(str, enum.Enum):
    """Course level enumeration"""
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
    EXPERT = "expert"


class LessonType(str, enum.Enum):
    """Lesson type enumeration"""
    VIDEO = "video"
    TEXT = "text"
    AUDIO = "audio"
    SLIDES = "slides"
    INTERACTIVE = "interactive"
    DOCUMENT = "document"
    QUIZ = "quiz"
    ASSIGNMENT = "assignment"


class Course(Base):
    """Course model"""
    __tablename__ = "courses"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=True)
    short_description = Column(String(500), nullable=True)
    thumbnail = Column(String(500), nullable=True)
    instructor_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    organization_id = Column(UUID(as_uuid=True), ForeignKey("organizations.id"), nullable=False)
    category_id = Column(UUID(as_uuid=True), ForeignKey("course_categories.id"), nullable=True)
    level = Column(Enum(CourseLevel), default=CourseLevel.BEGINNER, nullable=False)
    language = Column(String(10), default="en", nullable=False)
    duration = Column(Integer, default=0, nullable=False)  # in minutes
    price = Column(Numeric(10, 2), default=0, nullable=False)
    currency = Column(String(3), default="USD", nullable=False)
    is_free = Column(Boolean, default=True, nullable=False)
    is_published = Column(Boolean, default=False, nullable=False)
    is_featured = Column(Boolean, default=False, nullable=False)
    tags = Column(JSON, default=list)
    prerequisites = Column(JSON, default=list)
    learning_objectives = Column(JSON, default=list)
    skills_covered = Column(JSON, default=list)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    published_at = Column(DateTime(timezone=True), nullable=True)
    
    # Statistics
    enrollment_count = Column(Integer, default=0, nullable=False)
    rating = Column(Float, default=0.0, nullable=False)
    review_count = Column(Integer, default=0, nullable=False)
    completion_rate = Column(Float, default=0.0, nullable=False)
    
    # Relationships
    instructor = relationship("User", back_populates="created_courses", foreign_keys=[instructor_id])
    organization = relationship("Organization", back_populates="courses")
    category = relationship("CourseCategory", back_populates="courses")
    lessons = relationship("Lesson", back_populates="course", cascade="all, delete-orphan")
    enrollments = relationship("Enrollment", back_populates="course", cascade="all, delete-orphan")
    reviews = relationship("CourseReview", back_populates="course", cascade="all, delete-orphan")
    ai_interactions = relationship("AIInteraction", back_populates="course")
    
    def __repr__(self):
        return f"<Course(id={self.id}, title={self.title}, instructor_id={self.instructor_id})>"
    
    @property
    def total_lessons(self):
        """Get total number of lessons"""
        return len(self.lessons)
    
    @property
    def is_enrolled(self):
        """Check if user is enrolled (requires user context)"""
        # This would need to be implemented with user context
        return False


class Lesson(Base):
    """Lesson model"""
    __tablename__ = "lessons"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    course_id = Column(UUID(as_uuid=True), ForeignKey("courses.id"), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    content = Column(JSON, nullable=True)  # Flexible content structure
    type = Column(Enum(LessonType), nullable=False)
    duration = Column(Integer, default=0, nullable=False)  # in minutes
    order = Column(Integer, default=0, nullable=False)
    is_published = Column(Boolean, default=False, nullable=False)
    is_preview = Column(Boolean, default=False, nullable=False)
    prerequisites = Column(JSON, default=list)
    learning_objectives = Column(JSON, default=list)
    resources = Column(JSON, default=list)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    course = relationship("Course", back_populates="lessons")
    progress = relationship("LessonProgress", back_populates="lesson", cascade="all, delete-orphan")
    assignments = relationship("Assignment", back_populates="lesson", cascade="all, delete-orphan")
    quiz = relationship("Quiz", back_populates="lesson", uselist=False, cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Lesson(id={self.id}, title={self.title}, course_id={self.course_id})>"


class CourseCategory(Base):
    """Course category model"""
    __tablename__ = "course_categories"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), nullable=False, unique=True)
    description = Column(Text, nullable=True)
    icon = Column(String(100), nullable=True)
    color = Column(String(7), nullable=True)  # Hex color
    parent_id = Column(UUID(as_uuid=True), ForeignKey("course_categories.id"), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    parent = relationship("CourseCategory", remote_side=[id])
    children = relationship("CourseCategory", back_populates="parent")
    courses = relationship("Course", back_populates="category")
    
    def __repr__(self):
        return f"<CourseCategory(id={self.id}, name={self.name})>"


class CourseReview(Base):
    """Course review model"""
    __tablename__ = "course_reviews"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    course_id = Column(UUID(as_uuid=True), ForeignKey("courses.id"), nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    rating = Column(Integer, nullable=False)  # 1-5 stars
    title = Column(String(255), nullable=True)
    comment = Column(Text, nullable=True)
    is_verified = Column(Boolean, default=False, nullable=False)
    helpful_count = Column(Integer, default=0, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    course = relationship("Course", back_populates="reviews")
    user = relationship("User")
    
    def __repr__(self):
        return f"<CourseReview(id={self.id}, course_id={self.course_id}, rating={self.rating})>"


class Assignment(Base):
    """Assignment model"""
    __tablename__ = "assignments"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    lesson_id = Column(UUID(as_uuid=True), ForeignKey("lessons.id"), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    instructions = Column(Text, nullable=True)
    type = Column(String(50), nullable=False)  # essay, project, presentation, etc.
    due_date = Column(DateTime(timezone=True), nullable=True)
    points = Column(Integer, default=100, nullable=False)
    is_required = Column(Boolean, default=True, nullable=False)
    attachments = Column(JSON, default=list)
    rubric = Column(JSON, default=dict)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    lesson = relationship("Lesson", back_populates="assignments")
    submissions = relationship("AssignmentSubmission", back_populates="assignment", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Assignment(id={self.id}, title={self.title}, lesson_id={self.lesson_id})>"


class AssignmentSubmission(Base):
    """Assignment submission model"""
    __tablename__ = "assignment_submissions"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    assignment_id = Column(UUID(as_uuid=True), ForeignKey("assignments.id"), nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    content = Column(Text, nullable=True)
    attachments = Column(JSON, default=list)
    submitted_at = Column(DateTime(timezone=True), server_default=func.now())
    grade = Column(Integer, nullable=True)
    feedback = Column(Text, nullable=True)
    graded_at = Column(DateTime(timezone=True), nullable=True)
    graded_by_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    
    # Relationships
    assignment = relationship("Assignment", back_populates="submissions")
    user = relationship("User", foreign_keys=[user_id])
    graded_by = relationship("User", foreign_keys=[graded_by_id])
    
    def __repr__(self):
        return f"<AssignmentSubmission(id={self.id}, assignment_id={self.assignment_id}, user_id={self.user_id})>"


class Quiz(Base):
    """Quiz model"""
    __tablename__ = "quizzes"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    lesson_id = Column(UUID(as_uuid=True), ForeignKey("lessons.id"), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    questions = Column(JSON, nullable=False)  # Array of question objects
    time_limit = Column(Integer, nullable=True)  # in minutes
    attempts_allowed = Column(Integer, default=1, nullable=False)
    passing_score = Column(Integer, default=70, nullable=False)
    is_randomized = Column(Boolean, default=False, nullable=False)
    show_correct_answers = Column(Boolean, default=True, nullable=False)
    show_feedback = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    lesson = relationship("Lesson", back_populates="quiz")
    submissions = relationship("QuizSubmission", back_populates="quiz", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Quiz(id={self.id}, title={self.title}, lesson_id={self.lesson_id})>"


class QuizSubmission(Base):
    """Quiz submission model"""
    __tablename__ = "quiz_submissions"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    quiz_id = Column(UUID(as_uuid=True), ForeignKey("quizzes.id"), nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    answers = Column(JSON, nullable=False)  # Array of answer objects
    score = Column(Integer, default=0, nullable=False)
    completed_at = Column(DateTime(timezone=True), server_default=func.now())
    time_taken = Column(Integer, default=0, nullable=False)  # in seconds
    
    # Relationships
    quiz = relationship("Quiz", back_populates="submissions")
    user = relationship("User")
    
    def __repr__(self):
        return f"<QuizSubmission(id={self.id}, quiz_id={self.quiz_id}, user_id={self.user_id})>"







