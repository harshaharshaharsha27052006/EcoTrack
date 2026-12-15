import React, { useEffect, useState } from 'react';
import { Award, CheckCircle2, Lock } from 'lucide-react';
import { achievementsApi } from '../services/api';
import { ErrorState, LoadingState } from '../components/StateViews';
import type { AchievementsResponse } from '../types';

export const AchievementsPage: React.FC = () => {
  const [data, setData] = useState<AchievementsResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const loadAchievements = async () => {
    setLoading(true);
    setError('');
    try {
      const res = await achievementsApi.getAll();
      setData(res);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load achievements.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadAchievements();
  }, []);

  if (loading) return <LoadingState message="Evaluating sustainability achievements..." />;
  if (error) return <ErrorState message={error} onRetry={loadAchievements} />;
  if (!data) return null;

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">Achievements &amp; Badges</h1>
          <p className="text-sm text-slate-500">
            Badges are evaluated dynamically from your actual logged activities and carbon budgets.
          </p>
        </div>
        <div className="rounded-2xl border border-emerald-200 bg-emerald-50 px-4 py-2.5 text-sm font-semibold text-emerald-800 flex items-center gap-2 self-start">
          <Award className="w-5 h-5" />
          {data.unlocked_count} of {data.total_badges} Unlocked
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {data.badges.map((badge) => (
          <div
            key={badge.id}
            className={`rounded-2xl border p-5 transition-all ${
              badge.unlocked
                ? 'border-emerald-200 bg-white shadow-xs'
                : 'border-slate-200 bg-slate-50/70 opacity-90'
            }`}
          >
            <div className="flex items-start justify-between gap-3">
              <div
                className={`flex h-11 w-11 items-center justify-center rounded-xl ${
                  badge.unlocked
                    ? 'bg-emerald-100 text-emerald-700'
                    : 'bg-slate-200 text-slate-500'
                }`}
              >
                {badge.unlocked ? (
                  <CheckCircle2 className="w-6 h-6" />
                ) : (
                  <Lock className="w-5 h-5" />
                )}
              </div>
              <span
                className={`rounded-full px-2.5 py-0.5 text-[11px] font-semibold ${
                  badge.unlocked
                    ? 'bg-emerald-100 text-emerald-800'
                    : 'bg-slate-200 text-slate-600'
                }`}
              >
                {badge.unlocked ? 'Unlocked' : `${badge.progress_percentage}%`}
              </span>
            </div>

            <h3 className="mt-4 text-base font-bold text-slate-900">{badge.name}</h3>
            <p className="mt-1 text-sm text-slate-600">{badge.description}</p>
            <p className="mt-2 text-xs text-slate-500">
              <strong>Condition:</strong> {badge.condition}
            </p>

            <div className="mt-4">
              <div className="w-full h-2 rounded-full bg-slate-200 overflow-hidden">
                <div
                  className={`h-full rounded-full ${
                    badge.unlocked ? 'bg-emerald-600' : 'bg-slate-400'
                  }`}
                  style={{ width: `${badge.progress_percentage}%` }}
                />
              </div>
              {badge.unlocked && badge.unlocked_at && (
                <p className="mt-2 text-[11px] text-emerald-700 font-medium">
                  Unlocked on {new Date(badge.unlocked_at).toLocaleDateString()}
                </p>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
