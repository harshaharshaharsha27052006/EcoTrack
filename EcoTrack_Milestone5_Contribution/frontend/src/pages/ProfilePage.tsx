import React, { useEffect, useState } from 'react';
import { Loader2, Server, User as UserIcon } from 'lucide-react';
import { authApi, systemApi } from '../services/api';
import { useAuth } from '../context/AuthContext';
import { useToast } from '../context/ToastContext';

export const ProfilePage: React.FC = () => {
  const { user, setUser } = useAuth();
  const { showToast } = useToast();

  const [name, setName] = useState(user?.name || '');
  const [location, setLocation] = useState(user?.location || 'India');
  const [householdSize, setHouseholdSize] = useState(String(user?.household_size || 1));
  const [primaryCommute, setPrimaryCommute] = useState(user?.primary_commute || 'public_transit');
  const [dietPreference, setDietPreference] = useState(user?.diet_preference || 'mixed');
  const [saving, setSaving] = useState(false);

  const [health, setHealth] = useState<any>(null);

  useEffect(() => {
    systemApi.health().then(setHealth).catch(() => {});
  }, []);

  const handleSave = async (e: React.FormEvent) => {
    e.preventDefault();
    setSaving(true);
    try {
      const updated = await authApi.updateProfile({
        name: name.trim(),
        location: location.trim(),
        household_size: Number(householdSize) || 1,
        primary_commute: primaryCommute,
        diet_preference: dietPreference,
      });
      setUser(updated);
      showToast('Profile settings updated.', 'success');
    } catch (err) {
      showToast(err instanceof Error ? err.message : 'Update failed.', 'error');
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="max-w-3xl space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Profile &amp; Settings</h1>
        <p className="text-sm text-slate-500">
          Manage your EcoTrack account preferences and view backend integration status.
        </p>
      </div>

      <form
        onSubmit={handleSave}
        className="rounded-2xl border border-slate-200 bg-white p-6 shadow-xs space-y-4"
      >
        <h2 className="text-base font-semibold text-slate-900 flex items-center gap-2">
          <UserIcon className="w-4 h-4 text-emerald-600" />
          Personal Sustainability Profile
        </h2>

        <div className="grid sm:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-slate-700">Full Name</label>
            <input
              type="text"
              required
              value={name}
              onChange={(e) => setName(e.target.value)}
              className="mt-1 block w-full rounded-xl border border-slate-300 px-3.5 py-2 text-sm"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-slate-700">Email</label>
            <input
              type="email"
              disabled
              value={user?.email || ''}
              className="mt-1 block w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm text-slate-500"
            />
          </div>
        </div>

        <div className="grid sm:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-slate-700">Location / Region</label>
            <input
              type="text"
              value={location}
              onChange={(e) => setLocation(e.target.value)}
              className="mt-1 block w-full rounded-xl border border-slate-300 px-3.5 py-2 text-sm"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-slate-700">Household Size</label>
            <input
              type="number"
              min={1}
              max={20}
              value={householdSize}
              onChange={(e) => setHouseholdSize(e.target.value)}
              className="mt-1 block w-full rounded-xl border border-slate-300 px-3.5 py-2 text-sm"
            />
          </div>
        </div>

        <div className="grid sm:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-slate-700">Primary Commute</label>
            <select
              value={primaryCommute}
              onChange={(e) => setPrimaryCommute(e.target.value)}
              className="mt-1 block w-full rounded-xl border border-slate-300 px-3.5 py-2 text-sm bg-white"
            >
              <option value="public_transit">Public Transit (Metro / Bus / Train)</option>
              <option value="personal_car">Personal Car</option>
              <option value="two_wheeler">Motorcycle / Scooter</option>
              <option value="active">Walking / Bicycle</option>
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-slate-700">Diet Preference</label>
            <select
              value={dietPreference}
              onChange={(e) => setDietPreference(e.target.value)}
              className="mt-1 block w-full rounded-xl border border-slate-300 px-3.5 py-2 text-sm bg-white"
            >
              <option value="vegetarian">Vegetarian</option>
              <option value="vegan">Vegan</option>
              <option value="mixed">Mixed</option>
            </select>
          </div>
        </div>

        <button
          type="submit"
          disabled={saving}
          className="inline-flex items-center gap-2 rounded-xl bg-emerald-600 px-5 py-2.5 text-sm font-semibold text-white hover:bg-emerald-700 disabled:opacity-60"
        >
          {saving && <Loader2 className="w-4 h-4 animate-spin" />}
          Save Profile
        </button>
      </form>

      {health && (
        <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-xs space-y-3">
          <h2 className="text-base font-semibold text-slate-900 flex items-center gap-2">
            <Server className="w-4 h-4 text-emerald-600" />
            System &amp; External Integration Status
          </h2>
          <div className="grid sm:grid-cols-3 gap-3 text-xs">
            <div className="rounded-xl bg-slate-50 p-3 border border-slate-200">
              <p className="text-slate-500">Database Mode</p>
              <p className="mt-1 font-semibold text-slate-900">
                {health.database?.firebase_enabled ? 'Firebase Firestore' : 'Local JSON Fallback'}
              </p>
            </div>
            <div className="rounded-xl bg-slate-50 p-3 border border-slate-200">
              <p className="text-slate-500">Groq AI</p>
              <p className="mt-1 font-semibold text-slate-900">
                {health.integrations?.groq_configured ? 'Configured' : 'Not Configured'}
              </p>
            </div>
            <div className="rounded-xl bg-slate-50 p-3 border border-slate-200">
              <p className="text-slate-500">Carbon Interface API</p>
              <p className="mt-1 font-semibold text-slate-900">
                {health.integrations?.carbon_interface_configured ? 'Configured' : 'Not Configured'}
              </p>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
