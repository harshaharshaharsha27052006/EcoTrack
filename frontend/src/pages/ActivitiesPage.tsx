import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Filter, Pencil, PlusCircle, Trash2, X } from 'lucide-react';
import { activitiesApi } from '../services/api';
import { useToast } from '../context/ToastContext';
import { EmptyState, ErrorState, LoadingState } from '../components/StateViews';
import type { Activity, ActivityCategory } from '../types';

export const ActivitiesPage: React.FC = () => {
  const { showToast } = useToast();
  const [activities, setActivities] = useState<Activity[]>([]);
  const [totalKg, setTotalKg] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const [categoryFilter, setCategoryFilter] = useState<ActivityCategory | ''>('');
  const [startDate, setStartDate] = useState('');
  const [endDate, setEndDate] = useState('');

  const [editing, setEditing] = useState<Activity | null>(null);
  const [editQuantity, setEditQuantity] = useState('');
  const [editDate, setEditDate] = useState('');
  const [editNotes, setEditNotes] = useState('');

  const fetchActivities = async () => {
    setLoading(true);
    setError('');
    try {
      const res = await activitiesApi.list({
        category: categoryFilter || undefined,
        start_date: startDate || undefined,
        end_date: endDate || undefined,
      });
      setActivities(res.activities);
      setTotalKg(res.total_co2e_kg);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load activities.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchActivities();
  }, [categoryFilter, startDate, endDate]);

  const handleDelete = async (id: string) => {
    try {
      await activitiesApi.remove(id);
      showToast('Activity deleted.', 'success');
      fetchActivities();
    } catch (err) {
      showToast(err instanceof Error ? err.message : 'Delete failed.', 'error');
    }
  };

  const openEdit = (act: Activity) => {
    setEditing(act);
    setEditQuantity(String(act.input_quantity));
    setEditDate(act.activity_date);
    setEditNotes(act.notes || '');
  };

  const saveEdit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!editing) return;
    const qty = Number(editQuantity);
    if (!Number.isFinite(qty) || qty <= 0) {
      showToast('Quantity must be greater than zero.', 'error');
      return;
    }
    try {
      await activitiesApi.update(editing.id, {
        quantity: qty,
        activity_date: editDate,
        notes: editNotes,
      });
      showToast('Activity updated and emissions recalculated.', 'success');
      setEditing(null);
      fetchActivities();
    } catch (err) {
      showToast(err instanceof Error ? err.message : 'Update failed.', 'error');
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">My Activities</h1>
          <p className="text-sm text-slate-500">
            Filtered total: <strong className="text-slate-900">{totalKg.toFixed(2)} kg CO₂e</strong> across {activities.length} entries.
          </p>
        </div>
        <Link
          to="/track"
          className="inline-flex items-center gap-2 rounded-xl bg-emerald-600 px-4 py-2.5 text-sm font-semibold text-white hover:bg-emerald-700 self-start"
        >
          <PlusCircle className="w-4 h-4" />
          Log Activity
        </Link>
      </div>

      {/* Filters */}
      <div className="rounded-2xl border border-slate-200 bg-white p-4 flex flex-wrap items-end gap-4">
        <div className="flex items-center gap-2 text-xs font-semibold text-slate-600 uppercase tracking-wider self-center">
          <Filter className="w-4 h-4 text-emerald-600" />
          Filters
        </div>
        <div>
          <label className="block text-xs font-medium text-slate-600">Category</label>
          <select
            value={categoryFilter}
            onChange={(e) => setCategoryFilter(e.target.value as ActivityCategory | '')}
            className="mt-1 rounded-xl border border-slate-300 px-3 py-2 text-sm bg-white"
          >
            <option value="">All Categories</option>
            <option value="transportation">Transportation</option>
            <option value="food">Food</option>
            <option value="energy">Household Energy</option>
          </select>
        </div>
        <div>
          <label className="block text-xs font-medium text-slate-600">Start Date</label>
          <input
            type="date"
            value={startDate}
            onChange={(e) => setStartDate(e.target.value)}
            className="mt-1 rounded-xl border border-slate-300 px-3 py-2 text-sm"
          />
        </div>
        <div>
          <label className="block text-xs font-medium text-slate-600">End Date</label>
          <input
            type="date"
            value={endDate}
            onChange={(e) => setEndDate(e.target.value)}
            className="mt-1 rounded-xl border border-slate-300 px-3 py-2 text-sm"
          />
        </div>
        {(categoryFilter || startDate || endDate) && (
          <button
            onClick={() => {
              setCategoryFilter('');
              setStartDate('');
              setEndDate('');
            }}
            className="rounded-xl border border-slate-200 px-3 py-2 text-xs font-semibold text-slate-600 hover:bg-slate-100"
          >
            Clear
          </button>
        )}
      </div>

      {loading ? (
        <LoadingState message="Loading activity history..." />
      ) : error ? (
        <ErrorState message={error} onRetry={fetchActivities} />
      ) : activities.length === 0 ? (
        <EmptyState
          title="No matching activities found"
          description="Adjust your filters or log a new daily activity to start tracking."
        />
      ) : (
        <div className="rounded-2xl border border-slate-200 bg-white overflow-hidden shadow-xs">
          <div className="overflow-x-auto">
            <table className="min-w-full divide-y divide-slate-200 text-sm">
              <thead className="bg-slate-50 text-left text-xs font-semibold uppercase tracking-wider text-slate-500">
                <tr>
                  <th className="px-5 py-3.5">Date</th>
                  <th className="px-5 py-3.5">Category</th>
                  <th className="px-5 py-3.5">Activity</th>
                  <th className="px-5 py-3.5">Input</th>
                  <th className="px-5 py-3.5">CO₂e (kg)</th>
                  <th className="px-5 py-3.5 text-right">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {activities.map((act) => (
                  <tr key={act.id} className="hover:bg-slate-50/70">
                    <td className="px-5 py-3.5 whitespace-nowrap text-slate-600">{act.activity_date}</td>
                    <td className="px-5 py-3.5 whitespace-nowrap">
                      <span className="inline-flex rounded-full bg-emerald-50 px-2.5 py-0.5 text-xs font-semibold capitalize text-emerald-700">
                        {act.category}
                      </span>
                    </td>
                    <td className="px-5 py-3.5">
                      <p className="font-medium text-slate-900">{act.label}</p>
                      {act.notes && <p className="text-xs text-slate-500">{act.notes}</p>}
                    </td>
                    <td className="px-5 py-3.5 whitespace-nowrap text-slate-700">
                      {act.input_quantity} {act.input_unit}
                    </td>
                    <td className="px-5 py-3.5 whitespace-nowrap font-semibold text-slate-900">
                      {act.co2e_kg.toFixed(2)} kg
                    </td>
                    <td className="px-5 py-3.5 whitespace-nowrap text-right">
                      <button
                        onClick={() => openEdit(act)}
                        className="inline-flex items-center p-1.5 text-slate-500 hover:text-emerald-700"
                        title="Edit activity"
                      >
                        <Pencil className="w-4 h-4" />
                      </button>
                      <button
                        onClick={() => handleDelete(act.id)}
                        className="inline-flex items-center p-1.5 text-slate-500 hover:text-red-600 ml-1"
                        title="Delete activity"
                      >
                        <Trash2 className="w-4 h-4" />
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* Edit Modal */}
      {editing && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/40 p-4">
          <div className="w-full max-w-md rounded-2xl bg-white p-6 shadow-xl border border-slate-200">
            <div className="flex items-center justify-between mb-4">
              <h3 className="text-lg font-bold text-slate-900">Edit {editing.label}</h3>
              <button onClick={() => setEditing(null)} className="text-slate-400 hover:text-slate-600">
                <X className="w-5 h-5" />
              </button>
            </div>
            <form onSubmit={saveEdit} className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-slate-700">
                  Quantity ({editing.input_unit})
                </label>
                <input
                  type="number"
                  step="any"
                  min="0.01"
                  required
                  value={editQuantity}
                  onChange={(e) => setEditQuantity(e.target.value)}
                  className="mt-1 block w-full rounded-xl border border-slate-300 px-3.5 py-2 text-sm"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-slate-700">Date</label>
                <input
                  type="date"
                  required
                  value={editDate}
                  onChange={(e) => setEditDate(e.target.value)}
                  className="mt-1 block w-full rounded-xl border border-slate-300 px-3.5 py-2 text-sm"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-slate-700">Notes</label>
                <input
                  type="text"
                  value={editNotes}
                  onChange={(e) => setEditNotes(e.target.value)}
                  className="mt-1 block w-full rounded-xl border border-slate-300 px-3.5 py-2 text-sm"
                />
              </div>
              <div className="flex justify-end gap-2 pt-2">
                <button
                  type="button"
                  onClick={() => setEditing(null)}
                  className="rounded-xl border border-slate-300 px-4 py-2 text-sm font-semibold text-slate-700"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="rounded-xl bg-emerald-600 px-4 py-2 text-sm font-semibold text-white hover:bg-emerald-700"
                >
                  Save Changes
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
};
