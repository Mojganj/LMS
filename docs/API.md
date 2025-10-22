# API Documentation

## Overview

The AI-Powered LMS provides a comprehensive REST API built with FastAPI. The API is fully documented with OpenAPI/Swagger specifications and includes real-time WebSocket support.

## Base URL

- **Development**: `http://localhost:8000`
- **Production**: `https://your-domain.com`

## Authentication

The API uses JWT (JSON Web Token) authentication with refresh tokens for session management.

### Authentication Flow

1. **Login**: POST `/api/v1/auth/login`
2. **Use Access Token**: Include in `Authorization: Bearer <token>` header
3. **Refresh Token**: POST `/api/v1/auth/refresh` when access token expires

### Example Authentication

```bash
# Login
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123"
  }'

# Use authenticated endpoint
curl -X GET "http://localhost:8000/api/v1/users/profile" \
  -H "Authorization: Bearer <access_token>"
```

## API Endpoints

### Authentication Endpoints

#### POST `/api/v1/auth/login`
Login with email and password.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "password123",
  "remember_me": false
}
```

**Response:**
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "token_type": "bearer",
  "expires_in": 1800,
  "user": {
    "id": "uuid",
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "role": "student",
    "is_active": true,
    "created_at": "2024-01-01T00:00:00Z"
  }
}
```

#### POST `/api/v1/auth/register`
Register a new user.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "password123",
  "first_name": "John",
  "last_name": "Doe",
  "organization_id": "uuid"
}
```

#### POST `/api/v1/auth/refresh`
Refresh access token using refresh token.

**Request Body:**
```json
{
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

#### POST `/api/v1/auth/logout`
Logout and invalidate tokens.

### User Management Endpoints

#### GET `/api/v1/users/profile`
Get current user profile.

**Response:**
```json
{
  "id": "uuid",
  "email": "user@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "avatar": "https://example.com/avatar.jpg",
  "role": "student",
  "organization_id": "uuid",
  "is_active": true,
  "created_at": "2024-01-01T00:00:00Z",
  "preferences": {
    "theme": "light",
    "language": "en",
    "notifications": {
      "email": true,
      "push": true
    }
  }
}
```

#### PUT `/api/v1/users/profile`
Update user profile.

**Request Body:**
```json
{
  "first_name": "John",
  "last_name": "Doe",
  "avatar": "https://example.com/avatar.jpg",
  "preferences": {
    "theme": "dark",
    "language": "es"
  }
}
```

#### POST `/api/v1/users/change-password`
Change user password.

**Request Body:**
```json
{
  "current_password": "oldpassword",
  "new_password": "newpassword123"
}
```

### Course Management Endpoints

#### GET `/api/v1/courses`
Get list of courses with filtering and pagination.

**Query Parameters:**
- `page`: Page number (default: 1)
- `limit`: Items per page (default: 20)
- `category`: Filter by category
- `level`: Filter by level (beginner, intermediate, advanced, expert)
- `search`: Search query
- `is_free`: Filter free courses
- `sort_by`: Sort field (title, created_at, rating, price)
- `sort_order`: Sort direction (asc, desc)

**Response:**
```json
{
  "courses": [
    {
      "id": "uuid",
      "title": "Introduction to Python",
      "description": "Learn Python programming from scratch",
      "thumbnail": "https://example.com/thumbnail.jpg",
      "instructor": {
        "id": "uuid",
        "first_name": "Jane",
        "last_name": "Smith"
      },
      "category": "Programming",
      "level": "beginner",
      "duration": 120,
      "price": 0,
      "is_free": true,
      "rating": 4.5,
      "enrollment_count": 150,
      "created_at": "2024-01-01T00:00:00Z"
    }
  ],
  "total": 50,
  "page": 1,
  "limit": 20,
  "pages": 3
}
```

#### GET `/api/v1/courses/{course_id}`
Get detailed course information.

**Response:**
```json
{
  "id": "uuid",
  "title": "Introduction to Python",
  "description": "Learn Python programming from scratch",
  "short_description": "A comprehensive Python course for beginners",
  "thumbnail": "https://example.com/thumbnail.jpg",
  "instructor": {
    "id": "uuid",
    "first_name": "Jane",
    "last_name": "Smith",
    "avatar": "https://example.com/avatar.jpg"
  },
  "organization": {
    "id": "uuid",
    "name": "Tech Academy"
  },
  "category": {
    "id": "uuid",
    "name": "Programming"
  },
  "level": "beginner",
  "language": "en",
  "duration": 120,
  "price": 0,
  "currency": "USD",
  "is_free": true,
  "is_published": true,
  "tags": ["python", "programming", "beginner"],
  "prerequisites": [],
  "learning_objectives": [
    "Understand Python syntax",
    "Write basic programs",
    "Use Python libraries"
  ],
  "skills_covered": ["Python", "Programming", "Problem Solving"],
  "lessons": [
    {
      "id": "uuid",
      "title": "Python Basics",
      "description": "Introduction to Python syntax",
      "type": "video",
      "duration": 30,
      "order": 1,
      "is_preview": true
    }
  ],
  "enrollment_count": 150,
  "rating": 4.5,
  "review_count": 25,
  "completion_rate": 0.85,
  "created_at": "2024-01-01T00:00:00Z"
}
```

#### POST `/api/v1/courses`
Create a new course (Instructor/Admin only).

**Request Body:**
```json
{
  "title": "Advanced Python Programming",
  "description": "Advanced Python concepts and techniques",
  "short_description": "Master advanced Python programming",
  "category_id": "uuid",
  "level": "advanced",
  "language": "en",
  "price": 99.99,
  "currency": "USD",
  "is_free": false,
  "tags": ["python", "advanced", "programming"],
  "learning_objectives": [
    "Master advanced Python concepts",
    "Build complex applications",
    "Optimize Python code"
  ],
  "skills_covered": ["Advanced Python", "Design Patterns", "Performance"]
}
```

#### PUT `/api/v1/courses/{course_id}`
Update course (Instructor/Admin only).

#### DELETE `/api/v1/courses/{course_id}`
Delete course (Admin only).

#### POST `/api/v1/courses/{course_id}/enroll`
Enroll in a course.

#### GET `/api/v1/courses/enrolled`
Get user's enrolled courses.

### Lesson Management Endpoints

#### GET `/api/v1/courses/{course_id}/lessons`
Get lessons for a course.

**Response:**
```json
{
  "lessons": [
    {
      "id": "uuid",
      "title": "Python Basics",
      "description": "Introduction to Python syntax",
      "type": "video",
      "duration": 30,
      "order": 1,
      "is_published": true,
      "is_preview": true,
      "content": {
        "video": {
          "url": "https://example.com/video.mp4",
          "thumbnail": "https://example.com/thumb.jpg",
          "duration": 1800,
          "transcript": "Welcome to Python basics..."
        }
      },
      "resources": [
        {
          "id": "uuid",
          "title": "Python Cheat Sheet",
          "type": "file",
          "url": "https://example.com/cheatsheet.pdf",
          "is_required": true
        }
      ],
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

#### GET `/api/v1/courses/{course_id}/lessons/{lesson_id}`
Get detailed lesson information.

#### POST `/api/v1/courses/{course_id}/lessons`
Create a new lesson (Instructor/Admin only).

#### PUT `/api/v1/courses/{course_id}/lessons/{lesson_id}`
Update lesson (Instructor/Admin only).

#### DELETE `/api/v1/courses/{course_id}/lessons/{lesson_id}`
Delete lesson (Admin only).

#### POST `/api/v1/courses/{course_id}/lessons/{lesson_id}/complete`
Mark lesson as completed.

### AI Integration Endpoints

#### POST `/api/v1/ai/chat`
Chat with AI assistant.

**Request Body:**
```json
{
  "message": "What is machine learning?",
  "session_id": "uuid",
  "course_id": "uuid",
  "model": "gpt-4",
  "temperature": 0.7,
  "max_tokens": 1000,
  "metadata": {
    "context": "python_course"
  }
}
```

**Response:**
```json
{
  "response": "Machine learning is a subset of artificial intelligence...",
  "session_id": "uuid",
  "model": "gpt-4",
  "usage": {
    "prompt_tokens": 20,
    "completion_tokens": 150,
    "total_tokens": 170
  },
  "response_time": 1.2
}
```

#### POST `/api/v1/ai/recommendations`
Get AI-powered course recommendations.

**Request Body:**
```json
{
  "type": "course",
  "limit": 10,
  "filters": {
    "level": "beginner",
    "category": "programming"
  }
}
```

**Response:**
```json
{
  "recommendations": [
    {
      "id": "uuid",
      "title": "Python for Beginners",
      "description": "Learn Python from scratch",
      "confidence": 0.95,
      "reasoning": "Based on your interest in programming and beginner level"
    }
  ]
}
```

#### POST `/api/v1/ai/rag-query`
Query knowledge base using RAG.

**Request Body:**
```json
{
  "query": "How do I create a Python function?",
  "course_id": "uuid",
  "limit": 5
}
```

**Response:**
```json
{
  "answer": "To create a Python function, use the 'def' keyword...",
  "sources": [
    {
      "content": "Python functions are defined using the def keyword...",
      "metadata": {
        "lesson_id": "uuid",
        "course_id": "uuid",
        "title": "Python Functions"
      }
    }
  ],
  "context": "Python functions are defined using the def keyword..."
}
```

#### POST `/api/v1/ai/generate-content`
Generate educational content using AI.

**Request Body:**
```json
{
  "content_type": "lesson",
  "topic": "Python Functions",
  "level": "beginner",
  "requirements": {
    "length": "medium",
    "style": "educational",
    "include_examples": true
  }
}
```

#### POST `/api/v1/ai/learning-path`
Generate personalized learning path.

**Request Body:**
```json
{
  "goals": ["Learn Python", "Build web applications"],
  "current_skills": ["HTML", "CSS"],
  "target_skills": ["Python", "Django", "JavaScript"]
}
```

### Analytics Endpoints

#### GET `/api/v1/analytics/dashboard`
Get dashboard analytics.

**Response:**
```json
{
  "user_stats": {
    "courses_enrolled": 5,
    "courses_completed": 2,
    "lessons_completed": 15,
    "total_study_time": 1200,
    "current_streak": 7
  },
  "progress_overview": {
    "completion_rate": 0.75,
    "average_score": 85,
    "time_spent_this_week": 300
  },
  "recent_activity": [
    {
      "type": "lesson_completed",
      "course": "Python Basics",
      "lesson": "Variables and Data Types",
      "timestamp": "2024-01-01T10:00:00Z"
    }
  ]
}
```

#### GET `/api/v1/analytics/courses/{course_id}`
Get course-specific analytics.

#### GET `/api/v1/analytics/users/{user_id}/progress`
Get user progress analytics.

### File Upload Endpoints

#### POST `/api/v1/upload/avatar`
Upload user avatar.

**Request:** Multipart form data with `avatar` file.

**Response:**
```json
{
  "url": "https://example.com/avatars/user123.jpg",
  "filename": "user123.jpg",
  "size": 1024000,
  "mime_type": "image/jpeg"
}
```

#### POST `/api/v1/upload/course-thumbnail`
Upload course thumbnail.

#### POST `/api/v1/upload/lesson-content`
Upload lesson content files.

## WebSocket Endpoints

### Real-time Features

#### Connection: `ws://localhost:8000/ws/{user_id}`

**Authentication:** Include JWT token in connection headers.

**Message Types:**

1. **Chat Messages:**
```json
{
  "type": "chat_message",
  "data": {
    "message": "Hello, how can I help?",
    "session_id": "uuid"
  }
}
```

2. **Progress Updates:**
```json
{
  "type": "progress_update",
  "data": {
    "course_id": "uuid",
    "lesson_id": "uuid",
    "progress": 0.75,
    "completed": true
  }
}
```

3. **Notifications:**
```json
{
  "type": "notification",
  "data": {
    "title": "New Assignment",
    "message": "You have a new assignment in Python Basics",
    "type": "assignment",
    "course_id": "uuid"
  }
}
```

## Error Handling

### Error Response Format

```json
{
  "detail": "Error message",
  "error_code": "VALIDATION_ERROR",
  "status_code": 400,
  "timestamp": "2024-01-01T00:00:00Z"
}
```

### Common Error Codes

- `400`: Bad Request - Invalid request data
- `401`: Unauthorized - Authentication required
- `403`: Forbidden - Insufficient permissions
- `404`: Not Found - Resource not found
- `422`: Validation Error - Invalid input data
- `429`: Too Many Requests - Rate limit exceeded
- `500`: Internal Server Error - Server error

### Example Error Responses

```json
// Validation Error
{
  "detail": "Validation error",
  "errors": [
    {
      "field": "email",
      "message": "Invalid email format"
    }
  ],
  "status_code": 422
}

// Authentication Error
{
  "detail": "Could not validate credentials",
  "status_code": 401
}

// Permission Error
{
  "detail": "Insufficient permissions",
  "status_code": 403
}
```

## Rate Limiting

The API implements rate limiting to prevent abuse:

- **General API**: 60 requests per minute
- **Authentication**: 5 requests per minute
- **AI Endpoints**: 10 requests per minute
- **File Upload**: 5 requests per minute

Rate limit headers are included in responses:
```
X-RateLimit-Limit: 60
X-RateLimit-Remaining: 59
X-RateLimit-Reset: 1640995200
```

## Pagination

List endpoints support pagination:

**Query Parameters:**
- `page`: Page number (default: 1)
- `limit`: Items per page (default: 20, max: 100)

**Response Format:**
```json
{
  "data": [...],
  "total": 100,
  "page": 1,
  "limit": 20,
  "pages": 5,
  "has_next": true,
  "has_prev": false
}
```

## Filtering and Sorting

Many endpoints support filtering and sorting:

**Query Parameters:**
- `search`: Text search
- `filter`: Field-specific filters
- `sort_by`: Sort field
- `sort_order`: Sort direction (asc/desc)

**Example:**
```
GET /api/v1/courses?search=python&category=programming&level=beginner&sort_by=rating&sort_order=desc
```

## API Versioning

The API uses URL versioning:
- Current version: `/api/v1/`
- Future versions: `/api/v2/`, `/api/v3/`

## SDK and Client Libraries

### JavaScript/TypeScript

```typescript
import { LMSClient } from '@lms/sdk';

const client = new LMSClient({
  baseURL: 'https://api.lms.com',
  apiKey: 'your-api-key'
});

// Get courses
const courses = await client.courses.list({
  search: 'python',
  limit: 10
});

// Chat with AI
const response = await client.ai.chat({
  message: 'What is machine learning?',
  sessionId: 'session-123'
});
```

### Python

```python
from lms_sdk import LMSClient

client = LMSClient(
    base_url='https://api.lms.com',
    api_key='your-api-key'
)

# Get courses
courses = client.courses.list(search='python', limit=10)

# Chat with AI
response = client.ai.chat(
    message='What is machine learning?',
    session_id='session-123'
)
```

## Interactive Documentation

Access the interactive API documentation at:
- **Swagger UI**: `/docs`
- **ReDoc**: `/redoc`
- **OpenAPI JSON**: `/openapi.json`

The documentation includes:
- Complete endpoint descriptions
- Request/response examples
- Authentication requirements
- Interactive testing interface
- Schema definitions
- Error code explanations

This comprehensive API documentation provides everything needed to integrate with the AI-Powered LMS system.






