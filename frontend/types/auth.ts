export interface User {
  id: string
  email: string
  first_name: string
  last_name: string
  avatar?: string
  role: UserRole
  organization_id?: string
  organization?: Organization
  is_active: boolean
  created_at: string
  updated_at: string
  last_login?: string
  preferences?: UserPreferences
}

export interface Organization {
  id: string
  name: string
  description?: string
  logo?: string
  domain?: string
  settings: OrganizationSettings
  created_at: string
  updated_at: string
}

export interface UserPreferences {
  theme: 'light' | 'dark' | 'system'
  language: string
  timezone: string
  notifications: NotificationSettings
  accessibility: AccessibilitySettings
}

export interface NotificationSettings {
  email: boolean
  push: boolean
  course_updates: boolean
  assignment_reminders: boolean
  ai_recommendations: boolean
}

export interface AccessibilitySettings {
  high_contrast: boolean
  large_text: boolean
  screen_reader: boolean
  keyboard_navigation: boolean
}

export interface OrganizationSettings {
  allow_registration: boolean
  require_approval: boolean
  default_role: UserRole
  features: OrganizationFeatures
}

export interface OrganizationFeatures {
  ai_tutoring: boolean
  analytics: boolean
  custom_branding: boolean
  api_access: boolean
  advanced_reporting: boolean
}

export type UserRole = 'student' | 'instructor' | 'admin' | 'super_admin'

export interface LoginCredentials {
  email: string
  password: string
  remember_me?: boolean
}

export interface RegisterData {
  email: string
  password: string
  first_name: string
  last_name: string
  organization_id?: string
  invite_token?: string
}

export interface AuthResponse {
  access_token: string
  refresh_token: string
  token_type: string
  expires_in: number
  user: User
}

export interface PasswordResetRequest {
  email: string
}

export interface PasswordResetConfirm {
  token: string
  password: string
}

export interface ChangePasswordRequest {
  current_password: string
  new_password: string
}

export interface UserProfile {
  id: string
  email: string
  first_name: string
  last_name: string
  avatar?: string
  bio?: string
  location?: string
  website?: string
  social_links?: SocialLinks
  skills?: string[]
  interests?: string[]
  learning_goals?: string[]
}

export interface SocialLinks {
  linkedin?: string
  twitter?: string
  github?: string
  portfolio?: string
}

export interface UserStats {
  courses_enrolled: number
  courses_completed: number
  lessons_completed: number
  total_study_time: number
  achievements: Achievement[]
  streak_days: number
  level: number
  xp: number
}

export interface Achievement {
  id: string
  name: string
  description: string
  icon: string
  earned_at: string
  category: 'learning' | 'engagement' | 'completion' | 'social'
}







