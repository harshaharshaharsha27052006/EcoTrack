export type ActivityCategory = 'transportation' | 'food' | 'energy';
export type BudgetPeriod = 'daily' | 'weekly' | 'monthly';

export interface User {
  user_id: string;
  name: string;
  email: string;
  location?: string;
  household_size?: number;
  primary_commute?: string;
  diet_preference?: string;
  created_at?: string;
  updated_at?: string;
}

export interface EmissionFactor {
  id: string;
  category: ActivityCategory;
  activity_type: string;
  label: string;
  factor: number;
  unit: string;
  unit_group: string;
  supported_units: string[];
  geography: string;
  source: string;
  is_approximate: boolean;
  last_updated: string;
}

export interface ExternalEstimate {
  configured: boolean;
  supported: boolean;
  status: string;
  estimate_id?: string;
  carbon_kg?: number;
  carbon_g?: number;
  source?: string;
  message?: string;
}

export interface Activity {
  id: string;
  user_id: string;
  category: ActivityCategory;
  activity_type: string;
  label: string;
  input_quantity: number;
  input_unit: string;
  base_quantity: number;
  base_unit: string;
  emission_factor: number;
  factor_unit: string;
  factor_source: string;
  geography: string;
  is_approximate: boolean;
  co2e_kg: number;
  calculation_source: string;
  activity_date: string;
  notes?: string;
  metadata?: Record<string, unknown>;
  external_estimate?: ExternalEstimate | null;
  created_at: string;
  updated_at: string;
}

export interface BudgetProgress {
  period: BudgetPeriod;
  configured: boolean;
  total_budget_kg: number;
  actual_emissions_kg: number;
  previous_period_emissions_kg: number;
  remaining_budget_kg: number;
  usage_percentage: number;
  status: 'Within Budget' | 'Approaching Budget Limit' | 'Budget Exceeded' | 'No Budget Set';
  start_date: string;
  end_date: string;
  category_breakdown: Record<ActivityCategory, number>;
  updated_at?: string;
}

export interface Badge {
  id: string;
  name: string;
  description: string;
  condition: string;
  icon: string;
  unlocked: boolean;
  progress_percentage: number;
  unlocked_at: string | null;
}

export interface AchievementsResponse {
  total_badges: number;
  unlocked_count: number;
  locked_count: number;
  badges: Badge[];
  unlocked_badges: Badge[];
  locked_badges: Badge[];
}

export interface Recommendation {
  title: string;
  description: string;
  category: string;
  priority: 'High' | 'Medium' | 'Low';
  reason: string;
  suggested_action: string;
  potential_impact?: string;
}

export interface RecommendationBatch {
  id: string;
  recommendations: Recommendation[];
  meta: {
    model?: string;
    provider?: string;
    total_emissions_kg?: number;
  };
  created_at: string;
}

export interface AnalyticsSummary {
  total_emissions_kg: number;
  today_emissions_kg: number;
  weekly_emissions_kg: number;
  monthly_emissions_kg: number;
  activity_count: number;
  category_totals: Record<ActivityCategory, number>;
  category_breakdown: Array<{
    category: ActivityCategory;
    co2e_kg: number;
    percentage: number;
  }>;
  daily_trends: Array<{
    date: string;
    transportation: number;
    food: number;
    energy: number;
    total: number;
  }>;
  weekly_trends: Array<{
    week: string;
    start_date: string;
    end_date: string;
    transportation: number;
    food: number;
    energy: number;
    total: number;
  }>;
}
