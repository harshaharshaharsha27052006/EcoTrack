import axios from 'axios';
import type {
  AchievementsResponse,
  Activity,
  ActivityCategory,
  AnalyticsSummary,
  BudgetPeriod,
  BudgetProgress,
  EmissionFactor,
  RecommendationBatch,
  User,
} from '../types';

const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || 'http://localhost:5000/api';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 25000,
  headers: {
    'Content-Type': 'application/json',
  },
});

apiClient.interceptors.request.use((config) => {
  const token = localStorage.getItem('ecotrack_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    const message =
      error?.response?.data?.error ||
      error?.message ||
      'An unexpected network error occurred.';
    return Promise.reject(new Error(message));
  }
);

export const authApi = {
  register: async (payload: {
    name: string;
    email: string;
    password: string;
    location?: string;
  }) => {
    const { data } = await apiClient.post('/auth/register', payload);
    return data.data as { token: string; user: User };
  },
  login: async (payload: {
    email?: string;
    password?: string;
    firebase_id_token?: string;
  }) => {
    const { data } = await apiClient.post('/auth/login', payload);
    return data.data as { token: string; user: User };
  },
  getProfile: async () => {
    const { data } = await apiClient.get('/auth/profile');
    return data.data.user as User;
  },
  updateProfile: async (payload: Partial<User>) => {
    const { data } = await apiClient.put('/auth/profile', payload);
    return data.data.user as User;
  },
};

export const activitiesApi = {
  list: async (params?: {
    category?: ActivityCategory | '';
    start_date?: string;
    end_date?: string;
  }) => {
    const { data } = await apiClient.get('/activities', { params });
    return data.data as {
      activities: Activity[];
      count: number;
      total_co2e_kg: number;
    };
  },
  create: async (payload: {
    category: ActivityCategory;
    activity_type: string;
    quantity: number;
    unit: string;
    activity_date: string;
    notes?: string;
    metadata?: Record<string, unknown>;
    verify_external?: boolean;
  }) => {
    const { data } = await apiClient.post('/activities', payload);
    return data.data as { activity: Activity; unlocked_badges_count: number };
  },
  update: async (
    id: string,
    payload: Partial<{
      category: ActivityCategory;
      activity_type: string;
      quantity: number;
      unit: string;
      activity_date: string;
      notes: string;
    }>
  ) => {
    const { data } = await apiClient.put(`/activities/${id}`, payload);
    return data.data.activity as Activity;
  },
  remove: async (id: string) => {
    await apiClient.delete(`/activities/${id}`);
  },
};

export const calculationsApi = {
  getFactors: async (category?: ActivityCategory) => {
    const { data } = await apiClient.get('/calculations/factors', {
      params: category ? { category } : undefined,
    });
    return data.data.factors as EmissionFactor[];
  },
  preview: async (payload: {
    category: ActivityCategory;
    activity_type: string;
    quantity: number;
    unit: string;
    verify_external?: boolean;
    metadata?: Record<string, unknown>;
  }) => {
    const { data } = await apiClient.post('/calculations/preview', payload);
    return data.data;
  },
};

export const budgetsApi = {
  getAll: async () => {
    const { data } = await apiClient.get('/budgets');
    return data.data.budgets as Record<BudgetPeriod, BudgetProgress>;
  },
  save: async (payload: { period: BudgetPeriod; amount_kg: number }) => {
    const { data } = await apiClient.post('/budgets', payload);
    return data.data.budgets as Record<BudgetPeriod, BudgetProgress>;
  },
};

export const achievementsApi = {
  getAll: async () => {
    const { data } = await apiClient.get('/achievements');
    return data.data as AchievementsResponse;
  },
};

export const recommendationsApi = {
  generate: async () => {
    const { data } = await apiClient.post('/recommendations/generate');
    return data.data;
  },
  history: async () => {
    const { data } = await apiClient.get('/recommendations');
    return data.data.history as RecommendationBatch[];
  },
};

export const analyticsApi = {
  summary: async (days = 30) => {
    const { data } = await apiClient.get('/analytics/summary', {
      params: { days },
    });
    return data.data as AnalyticsSummary;
  },
};

export const systemApi = {
  health: async () => {
    const { data } = await apiClient.get('/health');
    return data.data;
  },
};
