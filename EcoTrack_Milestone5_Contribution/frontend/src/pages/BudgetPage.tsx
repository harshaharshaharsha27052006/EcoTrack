import React, { useEffect, useState } from 'react';
import { Loader2, Wallet } from 'lucide-react';
import {
  Bar,
  BarChart,
  CartesianGrid,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts';
import { budgetsApi } from '../services/api';
import { useToast } from '../context/ToastContext';
import { ErrorState, LoadingState } from '../components/StateViews';
import type { BudgetPeriod, BudgetProgress } from '../types';

export const BudgetPage: React.FC = () => {
  const { showToast } = useToast();
  const [budgets, setBudgets] = useState<Record<BudgetPeriod, BudgetProgress> | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const [selectedPeriod, setSelectedPeriod] = useState<BudgetPeriod>('monthly');
  const [amountKg, setAmountKg] = useState('150');
  const [saving, setSaving] = useState(false);

  const loadBudgets = async () => {
    setLoading(true);
    setError('');
    try {
      const res = await budgetsApi.getAll();
      setBudgets(res);
      if (res[selectedPeriod]?.configured) {
        setAmountKg(String(res[selectedPeriod].total_budget_kg));
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load budgets.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadBudgets();
  }, []);

  const handlePeriodSelect = (p: BudgetPeriod) => {
    setSelectedPeriod(p);
    if (budgets?.[p]?.configured) {
      setAmountKg(String(budgets[p].total_budget_kg));
    } else {
      setAmountKg(p === 'daily' ? '5' : p === 'weekly' ? '35' : '150');
    }
  };

  const handleSave = async (e: React.FormEvent) => {
    e.preventDefault();
    const val = Number(amountKg);
    if (!Number.isFinite(val) || val <= 0) {
      showToast('Budget must be greater than zero.', 'error');
      return;
    }
    setSaving(true);
    try {
      const updated = await budgetsApi.save({ period: selectedPeriod, amount_kg: val });
      setBudgets(updated);
      showToast(`${selectedPeriod.toUpperCase()} carbon budget updated!`, 'success');
    } catch (err) {
      showToast(err instanceof Error ? err.message : 'Failed to save budget.', 'error');
    } finally {
      setSaving(false);
    }
  };

  if (loading) return <LoadingState message="Loading carbon budgets..." />;
  if (error) return <ErrorState message={error} onRetry={loadBudgets} />;
  if (!budgets) return null;

  const active = budgets[selectedPeriod];
  const categoryChartData = [
    { name: 'Transportation', kg: active.category_breakdown.transportation },
    { name: 'Food', kg: active.category_breakdown.food },
    { name: 'Energy', kg: active.category_breakdown.energy },
  ];

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Carbon Budget Management</h1>
        <p className="text-sm text-slate-500">
          Set daily, weekly, or monthly CO₂e limits and monitor your remaining carbon allowance.
        </p>
      </div>

      {/* Period Selector Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {(['daily', 'weekly', 'monthly'] as BudgetPeriod[]).map((p) => {
          const b = budgets[p];
          return (
            <button
              key={p}
              onClick={() => handlePeriodSelect(p)}
              className={`text-left rounded-2xl border p-5 transition-all ${
                selectedPeriod === p
                  ? 'border-emerald-600 bg-emerald-50/60 shadow-xs'
                  : 'border-slate-200 bg-white hover:bg-slate-50'
              }`}
            >
              <div className="flex items-center justify-between">
                <span className="text-sm font-bold capitalize text-slate-900">{p} Budget</span>
                <span
                  className={`rounded-full px-2.5 py-0.5 text-[11px] font-semibold ${
                    b.status === 'Within Budget'
                      ? 'bg-emerald-100 text-emerald-800'
                      : b.status === 'Approaching Budget Limit'
                      ? 'bg-amber-100 text-amber-800'
                      : b.status === 'Budget Exceeded'
                      ? 'bg-red-100 text-red-800'
                      : 'bg-slate-100 text-slate-600'
                  }`}
                >
                  {b.status}
                </span>
              </div>
              <p className="mt-3 text-xl font-bold text-slate-900">
                {b.configured ? `${b.actual_emissions_kg.toFixed(2)} / ${b.total_budget_kg} kg` : 'Not Set'}
              </p>
              <p className="mt-1 text-xs text-slate-500">
                {b.start_date} to {b.end_date}
              </p>
            </button>
          );
        })}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Configure Form */}
        <form
          onSubmit={handleSave}
          className="rounded-2xl border border-slate-200 bg-white p-6 shadow-xs space-y-5"
        >
          <h2 className="text-base font-semibold text-slate-900 flex items-center gap-2">
            <Wallet className="w-4 h-4 text-emerald-600" />
            Configure <span className="capitalize">{selectedPeriod}</span> Budget
          </h2>

          <div>
            <label className="block text-sm font-medium text-slate-700">
              Maximum Carbon Allowance (kg CO₂e)
            </label>
            <input
              type="number"
              step="any"
              min="0.1"
              required
              value={amountKg}
              onChange={(e) => setAmountKg(e.target.value)}
              className="mt-1.5 block w-full rounded-xl border border-slate-300 px-3.5 py-2.5 text-sm"
            />
          </div>

          <button
            type="submit"
            disabled={saving}
            className="inline-flex items-center gap-2 rounded-xl bg-emerald-600 px-5 py-2.5 text-sm font-semibold text-white hover:bg-emerald-700 disabled:opacity-60"
          >
            {saving && <Loader2 className="w-4 h-4 animate-spin" />}
            Save {selectedPeriod} Budget
          </button>

          {active.configured && (
            <div className="pt-4 border-t border-slate-100 space-y-3">
              <div className="flex justify-between text-sm">
                <span className="text-slate-600">Usage</span>
                <span className="font-bold text-slate-900">{active.usage_percentage}%</span>
              </div>
              <div className="w-full h-3 rounded-full bg-slate-100 overflow-hidden">
                <div
                  className={`h-full rounded-full ${
                    active.usage_percentage > 100
                      ? 'bg-red-500'
                      : active.usage_percentage >= 80
                      ? 'bg-amber-500'
                      : 'bg-emerald-600'
                  }`}
                  style={{ width: `${Math.min(active.usage_percentage, 100)}%` }}
                />
              </div>
              <div className="grid grid-cols-2 gap-3 text-xs pt-1">
                <div className="rounded-xl bg-slate-50 p-3">
                  <p className="text-slate-500">Remaining Allowance</p>
                  <p className={`text-base font-bold ${active.remaining_budget_kg < 0 ? 'text-red-600' : 'text-emerald-700'}`}>
                    {active.remaining_budget_kg.toFixed(2)} kg CO₂e
                  </p>
                </div>
                <div className="rounded-xl bg-slate-50 p-3">
                  <p className="text-slate-500">Previous Period</p>
                  <p className="text-base font-bold text-slate-900">
                    {active.previous_period_emissions_kg.toFixed(2)} kg CO₂e
                  </p>
                </div>
              </div>
            </div>
          )}
        </form>

        {/* Category Contribution Chart */}
        <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-xs">
          <h2 className="text-base font-semibold text-slate-900 mb-1">
            Category Contribution (<span className="capitalize">{selectedPeriod}</span>)
          </h2>
          <p className="text-xs text-slate-500 mb-4">
            Emissions consumed per category in the current {selectedPeriod} window
          </p>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={categoryChartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                <XAxis dataKey="name" tick={{ fontSize: 12 }} />
                <YAxis tick={{ fontSize: 11 }} />
                <Tooltip formatter={(val: number) => `${val.toFixed(2)} kg CO₂e`} />
                <Bar dataKey="kg" fill="#059669" radius={[8, 8, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>
    </div>
  );
};
