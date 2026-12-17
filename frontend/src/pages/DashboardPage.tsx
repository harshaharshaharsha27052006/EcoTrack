import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  Award,
  Calendar,
  Flame,
  Leaf,
  PlusCircle,
  Sparkles,
  TrendingUp,
  Wallet,
} from 'lucide-react';
import {
  Area,
  AreaChart,
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Pie,
  PieChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts';
import { StatCard } from '../components/StatCard';
import { EmptyState, ErrorState, LoadingState } from '../components/StateViews';
import {
  achievementsApi,
  analyticsApi,
  budgetsApi,
  recommendationsApi,
} from '../services/api';
import type {
  AchievementsResponse,
  AnalyticsSummary,
  BudgetPeriod,
  BudgetProgress,
  RecommendationBatch,
} from '../types';

const CATEGORY_COLORS: Record<string, string> = {
  transportation: '#059669',
  food: '#0284c7',
  energy: '#d97706',
};

export const DashboardPage: React.FC = () => {
  const [analytics, setAnalytics] = useState<AnalyticsSummary | null>(null);
  const [budgets, setBudgets] = useState<Record<BudgetPeriod, BudgetProgress> | null>(null);
  const [achievements, setAchievements] = useState<AchievementsResponse | null>(null);
  const [recHistory, setRecHistory] = useState<RecommendationBatch[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const loadDashboard = async () => {
    setLoading(true);
    setError('');
    try {
      const [aData, bData, achData, recData] = await Promise.all([
        analyticsApi.summary(14),
        budgetsApi.getAll(),
        achievementsApi.getAll(),
        recommendationsApi.history(),
      ]);
      setAnalytics(aData);
      setBudgets(bData);
      setAchievements(achData);
      setRecHistory(recData);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load dashboard.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadDashboard();
  }, []);

  if (loading) return <LoadingState message="Loading your sustainability dashboard..." />;
  if (error) return <ErrorState message={error} onRetry={loadDashboard} />;
  if (!analytics) return null;

  const activeBudget =
    (budgets?.monthly.configured && budgets.monthly) ||
    (budgets?.weekly.configured && budgets.weekly) ||
    (budgets?.daily.configured && budgets.daily) ||
    budgets?.monthly;

  const latestRecs = recHistory[0]?.recommendations?.slice(0, 3) || [];

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">Sustainability Dashboard</h1>
          <p className="text-sm text-slate-500">
            Real-time overview of your carbon footprint, budgets, and eco-progress.
          </p>
        </div>
        <Link
          to="/track"
          className="inline-flex items-center gap-2 rounded-xl bg-emerald-600 px-4 py-2.5 text-sm font-semibold text-white hover:bg-emerald-700 self-start"
        >
          <PlusCircle className="w-4 h-4" />
          Track New Activity
        </Link>
      </div>

      {/* Top KPI Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
        <StatCard
          title="Total Footprint"
          value={`${analytics.total_emissions_kg.toFixed(2)} kg`}
          subtitle={`${analytics.activity_count} logged activities`}
          icon={Leaf}
          accent="emerald"
        />
        <StatCard
          title="Today's Emissions"
          value={`${analytics.today_emissions_kg.toFixed(2)} kg`}
          subtitle={`Weekly: ${analytics.weekly_emissions_kg.toFixed(2)} kg CO₂e`}
          icon={Flame}
          accent="amber"
        />
        <StatCard
          title="Monthly Emissions"
          value={`${analytics.monthly_emissions_kg.toFixed(2)} kg`}
          subtitle={
            activeBudget?.configured
              ? `${activeBudget.usage_percentage}% of ${activeBudget.period} budget`
              : 'No active budget set'
          }
          icon={Calendar}
          accent="sky"
        />
        <StatCard
          title="Achievements"
          value={`${achievements?.unlocked_count ?? 0} / ${achievements?.total_badges ?? 8}`}
          subtitle="Badges unlocked from real activity"
          icon={Award}
          accent="emerald"
        />
      </div>

      {analytics.activity_count === 0 ? (
        <EmptyState
          title="No carbon activities logged yet"
          description="Log your first transportation, food, or household energy activity to unlock live emission charts, budget tracking, and AI sustainability recommendations."
          action={
            <Link
              to="/track"
              className="inline-flex items-center gap-2 rounded-xl bg-emerald-600 px-5 py-2.5 text-sm font-semibold text-white hover:bg-emerald-700"
            >
              <PlusCircle className="w-4 h-4" />
              Log Your First Activity
            </Link>
          }
        />
      ) : (
        <>
          {/* Charts Row */}
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            <div className="lg:col-span-2 rounded-2xl border border-slate-200 bg-white p-5 shadow-xs">
              <div className="flex items-center justify-between mb-4">
                <div>
                  <h2 className="text-base font-semibold text-slate-900 flex items-center gap-2">
                    <TrendingUp className="w-4 h-4 text-emerald-600" />
                    14-Day Emission Trend (kg CO₂e)
                  </h2>
                  <p className="text-xs text-slate-500">Daily total emissions across all categories</p>
                </div>
                <Link to="/analytics" className="text-xs font-semibold text-emerald-600 hover:underline">
                  View Full Analytics
                </Link>
              </div>
              <div className="h-64">
                <ResponsiveContainer width="100%" height="100%">
                  <AreaChart data={analytics.daily_trends}>
                    <defs>
                      <linearGradient id="ecoFill" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="5%" stopColor="#059669" stopOpacity={0.25} />
                        <stop offset="95%" stopColor="#059669" stopOpacity={0} />
                      </linearGradient>
                    </defs>
                    <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                    <XAxis dataKey="date" tick={{ fontSize: 11 }} tickFormatter={(v) => v.slice(5)} />
                    <YAxis tick={{ fontSize: 11 }} />
                    <Tooltip formatter={(val: number) => [`${val.toFixed(2)} kg CO₂e`, 'Total']} />
                    <Area
                      type="monotone"
                      dataKey="total"
                      stroke="#059669"
                      strokeWidth={2}
                      fill="url(#ecoFill)"
                    />
                  </AreaChart>
                </ResponsiveContainer>
              </div>
            </div>

            <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-xs">
              <h2 className="text-base font-semibold text-slate-900 mb-1">Category Breakdown</h2>
              <p className="text-xs text-slate-500 mb-4">Share of total CO₂e by category</p>
              <div className="h-52">
                <ResponsiveContainer width="100%" height="100%">
                  <PieChart>
                    <Pie
                      data={analytics.category_breakdown}
                      dataKey="co2e_kg"
                      nameKey="category"
                      innerRadius={48}
                      outerRadius={78}
                      paddingAngle={3}
                    >
                      {analytics.category_breakdown.map((entry) => (
                        <Cell
                          key={entry.category}
                          fill={CATEGORY_COLORS[entry.category] || '#64748b'}
                        />
                      ))}
                    </Pie>
                    <Tooltip formatter={(val: number) => `${val.toFixed(2)} kg CO₂e`} />
                  </PieChart>
                </ResponsiveContainer>
              </div>
              <div className="space-y-2 mt-2">
                {analytics.category_breakdown.map((item) => (
                  <div key={item.category} className="flex items-center justify-between text-xs">
                    <div className="flex items-center gap-2 capitalize font-medium text-slate-700">
                      <span
                        className="w-2.5 h-2.5 rounded-full"
                        style={{ backgroundColor: CATEGORY_COLORS[item.category] || '#64748b' }}
                      />
                      {item.category}
                    </div>
                    <span className="font-semibold text-slate-900">
                      {item.co2e_kg.toFixed(2)} kg ({item.percentage}%)
                    </span>
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Budget & Category Bar Row */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-xs">
              <div className="flex items-center justify-between mb-4">
                <h2 className="text-base font-semibold text-slate-900 flex items-center gap-2">
                  <Wallet className="w-4 h-4 text-emerald-600" />
                  Carbon Budget Status
                </h2>
                <Link to="/budget" className="text-xs font-semibold text-emerald-600 hover:underline">
                  Manage Budgets
                </Link>
              </div>
              {activeBudget?.configured ? (
                <div className="space-y-4">
                  <div className="flex items-center justify-between">
                    <span className="text-sm font-medium capitalize text-slate-700">
                      {activeBudget.period} Budget ({activeBudget.start_date} to {activeBudget.end_date})
                    </span>
                    <span
                      className={`rounded-full px-2.5 py-0.5 text-xs font-semibold ${
                        activeBudget.status === 'Within Budget'
                          ? 'bg-emerald-100 text-emerald-800'
                          : activeBudget.status === 'Approaching Budget Limit'
                          ? 'bg-amber-100 text-amber-800'
                          : 'bg-red-100 text-red-800'
                      }`}
                    >
                      {activeBudget.status}
                    </span>
                  </div>
                  <div className="w-full h-3 rounded-full bg-slate-100 overflow-hidden">
                    <div
                      className={`h-full rounded-full transition-all ${
                        activeBudget.usage_percentage > 100
                          ? 'bg-red-500'
                          : activeBudget.usage_percentage >= 80
                          ? 'bg-amber-500'
                          : 'bg-emerald-600'
                      }`}
                      style={{ width: `${Math.min(activeBudget.usage_percentage, 100)}%` }}
                    />
                  </div>
                  <div className="grid grid-cols-3 gap-3 text-center pt-1">
                    <div className="rounded-xl bg-slate-50 p-3">
                      <p className="text-[11px] text-slate-500">Total Budget</p>
                      <p className="text-sm font-bold text-slate-900">{activeBudget.total_budget_kg} kg</p>
                    </div>
                    <div className="rounded-xl bg-slate-50 p-3">
                      <p className="text-[11px] text-slate-500">Consumed</p>
                      <p className="text-sm font-bold text-slate-900">{activeBudget.actual_emissions_kg.toFixed(2)} kg</p>
                    </div>
                    <div className="rounded-xl bg-slate-50 p-3">
                      <p className="text-[11px] text-slate-500">Remaining</p>
                      <p className={`text-sm font-bold ${activeBudget.remaining_budget_kg < 0 ? 'text-red-600' : 'text-emerald-700'}`}>
                        {activeBudget.remaining_budget_kg.toFixed(2)} kg
                      </p>
                    </div>
                  </div>
                </div>
              ) : (
                <div className="py-6 text-center">
                  <p className="text-sm text-slate-500 mb-3">
                    You haven&apos;t configured a carbon budget yet.
                  </p>
                  <Link
                    to="/budget"
                    className="inline-flex items-center gap-1.5 rounded-xl bg-emerald-50 px-4 py-2 text-xs font-semibold text-emerald-700 hover:bg-emerald-100"
                  >
                    Set Carbon Budget
                  </Link>
                </div>
              )}
            </div>

            <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-xs">
              <h2 className="text-base font-semibold text-slate-900 mb-1">
                Category Comparison (kg CO₂e)
              </h2>
              <p className="text-xs text-slate-500 mb-4">Cumulative emissions per sector</p>
              <div className="h-48">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={analytics.category_breakdown}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                    <XAxis dataKey="category" tick={{ fontSize: 12 }} />
                    <YAxis tick={{ fontSize: 11 }} />
                    <Tooltip formatter={(val: number) => `${val.toFixed(2)} kg CO₂e`} />
                    <Bar dataKey="co2e_kg" radius={[8, 8, 0, 0]}>
                      {analytics.category_breakdown.map((entry) => (
                        <Cell
                          key={entry.category}
                          fill={CATEGORY_COLORS[entry.category] || '#059669'}
                        />
                      ))}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>
          </div>
        </>
      )}

      {/* AI Recommendations Preview */}
      <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-xs">
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-base font-semibold text-slate-900 flex items-center gap-2">
            <Sparkles className="w-4 h-4 text-emerald-600" />
            Latest AI Sustainability Recommendations
          </h2>
          <Link
            to="/recommendations"
            className="text-xs font-semibold text-emerald-600 hover:underline"
          >
            Open AI Coach
          </Link>
        </div>
        {latestRecs.length > 0 ? (
          <div className="grid md:grid-cols-3 gap-4">
            {latestRecs.map((rec, idx) => (
              <div key={idx} className="rounded-xl border border-slate-200 bg-slate-50 p-4">
                <div className="flex items-center justify-between gap-2 mb-2">
                  <span className="text-[11px] font-semibold uppercase tracking-wider text-emerald-700">
                    {rec.category}
                  </span>
                  <span className="rounded-full bg-white border border-slate-200 px-2 py-0.5 text-[11px] font-medium text-slate-700">
                    {rec.priority}
                  </span>
                </div>
                <h3 className="text-sm font-semibold text-slate-900">{rec.title}</h3>
                <p className="mt-1 text-xs text-slate-600 line-clamp-3">{rec.suggested_action}</p>
              </div>
            ))}
          </div>
        ) : (
          <p className="text-sm text-slate-500">
            Visit the <Link to="/recommendations" className="text-emerald-600 font-semibold hover:underline">AI Recommendations</Link> page to generate personalized advice from your logged activities using Groq LLM.
          </p>
        )}
      </div>
    </div>
  );
};
