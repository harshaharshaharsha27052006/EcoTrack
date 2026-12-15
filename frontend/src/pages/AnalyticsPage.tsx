import React, { useEffect, useState } from 'react';
import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Legend,
  Line,
  LineChart,
  Pie,
  PieChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts';
import { analyticsApi } from '../services/api';
import { EmptyState, ErrorState, LoadingState } from '../components/StateViews';
import type { AnalyticsSummary } from '../types';

const COLORS: Record<string, string> = {
  transportation: '#059669',
  food: '#0284c7',
  energy: '#d97706',
};

export const AnalyticsPage: React.FC = () => {
  const [days, setDays] = useState<number>(30);
  const [data, setData] = useState<AnalyticsSummary | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const loadAnalytics = async (rangeDays: number) => {
    setLoading(true);
    setError('');
    try {
      const res = await analyticsApi.summary(rangeDays);
      setData(res);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load analytics.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadAnalytics(days);
  }, [days]);

  if (loading) return <LoadingState message="Analyzing historical carbon trends..." />;
  if (error) return <ErrorState message={error} onRetry={() => loadAnalytics(days)} />;
  if (!data) return null;

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">Historical Emission Analytics</h1>
          <p className="text-sm text-slate-500">
            Explore daily, weekly, and category-wise CO₂e patterns from your stored records.
          </p>
        </div>
        <div className="inline-flex rounded-xl border border-slate-200 bg-white p-1 self-start">
          {[7, 14, 30, 90].map((d) => (
            <button
              key={d}
              onClick={() => setDays(d)}
              className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition-colors ${
                days === d
                  ? 'bg-emerald-600 text-white'
                  : 'text-slate-600 hover:bg-slate-100'
              }`}
            >
              {d} Days
            </button>
          ))}
        </div>
      </div>

      {data.activity_count === 0 ? (
        <EmptyState
          title="No analytics data available"
          description="Log activities across transportation, food, or energy to view historical emission trends."
        />
      ) : (
        <>
          <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-xs">
            <h2 className="text-base font-semibold text-slate-900 mb-1">
              Daily Emissions by Category ({days} Days)
            </h2>
            <p className="text-xs text-slate-500 mb-4">kg CO₂e per day</p>
            <div className="h-72">
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={data.daily_trends}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                  <XAxis dataKey="date" tick={{ fontSize: 11 }} tickFormatter={(v) => v.slice(5)} />
                  <YAxis tick={{ fontSize: 11 }} />
                  <Tooltip formatter={(val: number) => `${val.toFixed(2)} kg CO₂e`} />
                  <Legend />
                  <Line type="monotone" dataKey="transportation" stroke="#059669" strokeWidth={2} dot={false} />
                  <Line type="monotone" dataKey="food" stroke="#0284c7" strokeWidth={2} dot={false} />
                  <Line type="monotone" dataKey="energy" stroke="#d97706" strokeWidth={2} dot={false} />
                </LineChart>
              </ResponsiveContainer>
            </div>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-xs">
              <h2 className="text-base font-semibold text-slate-900 mb-1">
                Weekly Stacked Emissions (Last 8 Weeks)
              </h2>
              <p className="text-xs text-slate-500 mb-4">Week-over-week comparison</p>
              <div className="h-64">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={data.weekly_trends}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                    <XAxis dataKey="week" tick={{ fontSize: 11 }} />
                    <YAxis tick={{ fontSize: 11 }} />
                    <Tooltip formatter={(val: number) => `${val.toFixed(2)} kg CO₂e`} />
                    <Legend />
                    <Bar dataKey="transportation" stackId="a" fill="#059669" />
                    <Bar dataKey="food" stackId="a" fill="#0284c7" />
                    <Bar dataKey="energy" stackId="a" fill="#d97706" />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>

            <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-xs">
              <h2 className="text-base font-semibold text-slate-900 mb-1">
                Cumulative Share by Category
              </h2>
              <p className="text-xs text-slate-500 mb-4">
                Total: {data.total_emissions_kg.toFixed(2)} kg CO₂e
              </p>
              <div className="h-64">
                <ResponsiveContainer width="100%" height="100%">
                  <PieChart>
                    <Pie
                      data={data.category_breakdown}
                      dataKey="co2e_kg"
                      nameKey="category"
                      outerRadius={88}
                      label={({ category, percentage }) => `${category} (${percentage}%)`}
                    >
                      {data.category_breakdown.map((entry) => (
                        <Cell
                          key={entry.category}
                          fill={COLORS[entry.category] || '#64748b'}
                        />
                      ))}
                    </Pie>
                    <Tooltip formatter={(val: number) => `${val.toFixed(2)} kg CO₂e`} />
                  </PieChart>
                </ResponsiveContainer>
              </div>
            </div>
          </div>
        </>
      )}
    </div>
  );
};
