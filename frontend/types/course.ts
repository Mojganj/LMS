export interface Course {
  id: string
  title: string
  description: string
  short_description?: string
  thumbnail?: string
  instructor: User
  organization_id: string
  organization?: Organization
  category: CourseCategory
  level: CourseLevel
  language: string
  duration: number // in minutes
  price: number
  currency: string
  is_free: boolean
  is_published: boolean
  is_featured: boolean
  tags: string[]
  prerequisites: string[]
  learning_objectives: string[]
  skills_covered: string[]
  created_at: string
  updated_at: string
  published_at?: string
  enrollment_count: number
  rating: number
  review_count: number
  completion_rate: number
  lessons: Lesson[]
  enrollments?: Enrollment[]
  reviews?: Review[]
  progress?: CourseProgress
}

export interface Lesson {
  id: string
  course_id: string
  title: string
  description?: string
  content: LessonContent
  type: LessonType
  duration: number // in minutes
  order: number
  is_published: boolean
  is_preview: boolean
  prerequisites: string[]
  learning_objectives: string[]
  resources: Resource[]
  assignments?: Assignment[]
  quiz?: Quiz
  created_at: string
  updated_at: string
  progress?: LessonProgress
}

export interface LessonContent {
  text?: string
  video?: VideoContent
  audio?: AudioContent
  slides?: SlideContent
  interactive?: InteractiveContent
  document?: DocumentContent
}

export interface VideoContent {
  url: string
  thumbnail?: string
  duration: number
  transcript?: string
  captions?: Caption[]
  quality_options?: QualityOption[]
}

export interface AudioContent {
  url: string
  duration: number
  transcript?: string
  waveform?: number[]
}

export interface SlideContent {
  slides: Slide[]
  presentation_url?: string
}

export interface Slide {
  id: string
  title: string
  content: string
  image?: string
  order: number
}

export interface InteractiveContent {
  type: 'simulation' | 'game' | 'lab' | 'virtual_reality'
  url: string
  parameters?: Record<string, any>
  instructions?: string
}

export interface DocumentContent {
  url: string
  pages: number
  format: 'pdf' | 'doc' | 'ppt' | 'txt'
  downloadable: boolean
}

export interface Caption {
  start: number
  end: number
  text: string
  language: string
}

export interface QualityOption {
  quality: string
  url: string
  resolution: string
}

export interface Resource {
  id: string
  title: string
  description?: string
  type: ResourceType
  url?: string
  file?: FileResource
  is_required: boolean
  is_downloadable: boolean
  order: number
}

export interface FileResource {
  filename: string
  size: number
  mime_type: string
  url: string
}

export interface Assignment {
  id: string
  title: string
  description: string
  instructions: string
  type: AssignmentType
  due_date?: string
  points: number
  is_required: boolean
  attachments?: FileResource[]
  rubric?: Rubric
  submissions?: AssignmentSubmission[]
}

export interface Quiz {
  id: string
  title: string
  description?: string
  questions: Question[]
  time_limit?: number // in minutes
  attempts_allowed: number
  passing_score: number
  is_randomized: boolean
  show_correct_answers: boolean
  show_feedback: boolean
  submissions?: QuizSubmission[]
}

export interface Question {
  id: string
  type: QuestionType
  question: string
  options?: string[]
  correct_answer?: string | string[]
  explanation?: string
  points: number
  order: number
}

export interface Rubric {
  criteria: RubricCriteria[]
  total_points: number
}

export interface RubricCriteria {
  name: string
  description: string
  points: number
  levels: RubricLevel[]
}

export interface RubricLevel {
  name: string
  description: string
  points: number
}

export interface AssignmentSubmission {
  id: string
  student: User
  content: string
  attachments?: FileResource[]
  submitted_at: string
  grade?: number
  feedback?: string
  graded_at?: string
  graded_by?: User
}

export interface QuizSubmission {
  id: string
  student: User
  answers: QuizAnswer[]
  score: number
  completed_at: string
  time_taken: number
}

export interface QuizAnswer {
  question_id: string
  answer: string | string[]
  is_correct: boolean
  points_earned: number
}

export interface Enrollment {
  id: string
  user: User
  course: Course
  enrolled_at: string
  completed_at?: string
  progress: number
  last_accessed?: string
  certificate_issued?: boolean
  certificate_url?: string
}

export interface CourseProgress {
  id: string
  user_id: string
  course_id: string
  overall_progress: number
  lessons_completed: number
  total_lessons: number
  time_spent: number
  last_accessed: string
  completed_at?: string
  lesson_progress: LessonProgress[]
}

export interface LessonProgress {
  id: string
  user_id: string
  lesson_id: string
  is_completed: boolean
  time_spent: number
  last_position?: number
  completed_at?: string
  quiz_score?: number
  assignment_score?: number
}

export interface Review {
  id: string
  user: User
  course: Course
  rating: number
  title?: string
  comment?: string
  is_verified: boolean
  helpful_count: number
  created_at: string
  updated_at: string
}

export interface CourseCategory {
  id: string
  name: string
  description?: string
  icon?: string
  color?: string
  parent_id?: string
  children?: CourseCategory[]
}

export type CourseLevel = 'beginner' | 'intermediate' | 'advanced' | 'expert'
export type LessonType = 'video' | 'text' | 'audio' | 'slides' | 'interactive' | 'document' | 'quiz' | 'assignment'
export type ResourceType = 'file' | 'link' | 'video' | 'audio' | 'document' | 'tool'
export type AssignmentType = 'essay' | 'project' | 'presentation' | 'code' | 'design' | 'research'
export type QuestionType = 'multiple_choice' | 'true_false' | 'short_answer' | 'essay' | 'matching' | 'fill_blank'

export interface CourseFilters {
  category?: string
  level?: CourseLevel
  language?: string
  price_range?: [number, number]
  duration_range?: [number, number]
  rating_min?: number
  is_free?: boolean
  tags?: string[]
  instructor?: string
  organization?: string
}

export interface CourseSearchParams {
  query?: string
  filters?: CourseFilters
  sort_by?: 'relevance' | 'rating' | 'newest' | 'price' | 'duration'
  sort_order?: 'asc' | 'desc'
  page?: number
  limit?: number
}

export interface CourseStats {
  total_courses: number
  total_enrollments: number
  completion_rate: number
  average_rating: number
  total_revenue: number
  popular_categories: CategoryStats[]
  top_courses: Course[]
  recent_activity: Activity[]
}

export interface CategoryStats {
  category: CourseCategory
  course_count: number
  enrollment_count: number
  average_rating: number
}

export interface Activity {
  id: string
  type: 'enrollment' | 'completion' | 'review' | 'progress'
  user: User
  course: Course
  description: string
  created_at: string
}







