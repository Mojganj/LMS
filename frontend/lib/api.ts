import axios, { AxiosInstance, AxiosRequestConfig, AxiosResponse } from 'axios'
import toast from 'react-hot-toast'

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

// Create axios instance
const api: AxiosInstance = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Request interceptor to add auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Response interceptor to handle errors and token refresh
api.interceptors.response.use(
  (response: AxiosResponse) => {
    return response
  },
  async (error) => {
    const originalRequest = error.config

    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true

      try {
        const refreshToken = localStorage.getItem('refresh_token')
        if (refreshToken) {
          const response = await axios.post(`${API_BASE_URL}/auth/refresh`, {
            refresh_token: refreshToken,
          })

          const { access_token } = response.data
          localStorage.setItem('access_token', access_token)

          // Retry the original request
          originalRequest.headers.Authorization = `Bearer ${access_token}`
          return api(originalRequest)
        }
      } catch (refreshError) {
        // Refresh failed, redirect to login
        localStorage.removeItem('access_token')
        localStorage.removeItem('refresh_token')
        window.location.href = '/login'
        return Promise.reject(refreshError)
      }
    }

    // Handle other errors
    if (error.response?.status >= 500) {
      toast.error('Server error. Please try again later.')
    } else if (error.response?.status === 404) {
      toast.error('Resource not found.')
    } else if (error.response?.status === 403) {
      toast.error('Access denied.')
    } else if (error.response?.data?.detail) {
      toast.error(error.response.data.detail)
    } else if (error.message) {
      toast.error(error.message)
    }

    return Promise.reject(error)
  }
)

// API methods
export const authAPI = {
  login: (credentials: { email: string; password: string }) =>
    api.post('/auth/login', credentials),
  register: (data: {
    email: string
    password: string
    first_name: string
    last_name: string
    organization_id?: string
  }) => api.post('/auth/register', data),
  logout: () => api.post('/auth/logout'),
  refresh: (refreshToken: string) =>
    api.post('/auth/refresh', { refresh_token: refreshToken }),
  me: () => api.get('/auth/me'),
  forgotPassword: (email: string) =>
    api.post('/auth/forgot-password', { email }),
  resetPassword: (token: string, password: string) =>
    api.post('/auth/reset-password', { token, password }),
}

export const userAPI = {
  getProfile: () => api.get('/users/profile'),
  updateProfile: (data: any) => api.put('/users/profile', data),
  changePassword: (data: { current_password: string; new_password: string }) =>
    api.post('/users/change-password', data),
  uploadAvatar: (file: File) => {
    const formData = new FormData()
    formData.append('avatar', file)
    return api.post('/users/avatar', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    })
  },
}

export const courseAPI = {
  getCourses: (params?: any) => api.get('/courses', { params }),
  getCourse: (id: string) => api.get(`/courses/${id}`),
  createCourse: (data: any) => api.post('/courses', data),
  updateCourse: (id: string, data: any) => api.put(`/courses/${id}`, data),
  deleteCourse: (id: string) => api.delete(`/courses/${id}`),
  enrollCourse: (id: string) => api.post(`/courses/${id}/enroll`),
  getEnrolledCourses: () => api.get('/courses/enrolled'),
  getCourseProgress: (id: string) => api.get(`/courses/${id}/progress`),
  updateProgress: (id: string, data: any) =>
    api.post(`/courses/${id}/progress`, data),
}

export const lessonAPI = {
  getLessons: (courseId: string) => api.get(`/courses/${courseId}/lessons`),
  getLesson: (courseId: string, lessonId: string) =>
    api.get(`/courses/${courseId}/lessons/${lessonId}`),
  createLesson: (courseId: string, data: any) =>
    api.post(`/courses/${courseId}/lessons`, data),
  updateLesson: (courseId: string, lessonId: string, data: any) =>
    api.put(`/courses/${courseId}/lessons/${lessonId}`, data),
  deleteLesson: (courseId: string, lessonId: string) =>
    api.delete(`/courses/${courseId}/lessons/${lessonId}`),
  completeLesson: (courseId: string, lessonId: string) =>
    api.post(`/courses/${courseId}/lessons/${lessonId}/complete`),
}

export const aiAPI = {
  chat: (message: string, context?: any) =>
    api.post('/ai/chat', { message, context }),
  generateContent: (prompt: string, type: string) =>
    api.post('/ai/generate-content', { prompt, type }),
  getRecommendations: (userId: string) =>
    api.get(`/ai/recommendations/${userId}`),
  searchContent: (query: string, filters?: any) =>
    api.post('/ai/search', { query, filters }),
  summarizeContent: (content: string) =>
    api.post('/ai/summarize', { content }),
}

export const analyticsAPI = {
  getDashboard: () => api.get('/analytics/dashboard'),
  getCourseAnalytics: (courseId: string) =>
    api.get(`/analytics/courses/${courseId}`),
  getUserProgress: (userId: string) =>
    api.get(`/analytics/users/${userId}/progress`),
  getEngagementMetrics: () => api.get('/analytics/engagement'),
}

export const organizationAPI = {
  getOrganizations: () => api.get('/organizations'),
  getOrganization: (id: string) => api.get(`/organizations/${id}`),
  createOrganization: (data: any) => api.post('/organizations', data),
  updateOrganization: (id: string, data: any) =>
    api.put(`/organizations/${id}`, data),
  getMembers: (id: string) => api.get(`/organizations/${id}/members`),
  inviteMember: (id: string, data: any) =>
    api.post(`/organizations/${id}/invite`, data),
}

export { api }
export default api







