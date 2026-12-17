import React, { useEffect, useMemo, useState } from 'react';
import { Calculator, Car, CheckCircle2, Loader2, ShieldCheck, Utensils, Zap } from 'lucide-react';
import { activitiesApi, calculationsApi } from '../services/api';
import { useToast } from '../context/ToastContext';
import type { Activity, ActivityCategory, EmissionFactor, ExternalEstimate } from '../types';

const CATEGORY_TABS: Array<{ id: ActivityCategory; label: string; icon: React.ElementType }> = [
  { id: 'transportation', label: 'Transportation', icon: Car },
  { id: 'food', label: 'Food Consumption', icon: Utensils },
  { id: 'energy', label: 'Household Energy', icon: Zap },
];

export const TrackActivityPage: React.FC = () => {
  const { showToast } = useToast();
  const [factors, setFactors] = useState<EmissionFactor[]>([]);
  const [category, setCategory] = useState<ActivityCategory>('transportation');
  const [activityType, setActivityType] = useState<string>('car_petrol');
  const [quantity, setQuantity] = useState<string>('10');
  const [unit, setUnit] = useState<string>('km');
  const [activityDate, setActivityDate] = useState<string>(() =>
    new Date().toISOString().slice(0, 10)
  );
  const [notes, setNotes] = useState<string>('');
  const [verifyExternal, setVerifyExternal] = useState<boolean>(false);
  const [countryCode, setCountryCode] = useState<string>('in');
  const [depAirport, setDepAirport] = useState<string>('');
  const [destAirport, setDestAirport] = useState<string>('');

  const [previewKg, setPreviewKg] = useState<number | null>(null);
  const [submitting, setSubmitting] = useState<boolean>(false);
  const [lastLogged, setLastLogged] = useState<{
    activity: Activity;
    external?: ExternalEstimate | null;
  } | null>(null);

  useEffect(() => {
    calculationsApi.getFactors().then(setFactors).catch(() => {});
  }, []);

  const categoryFactors = useMemo(
    () => factors.filter((f) => f.category === category),
    [factors, category]
  );

  const selectedFactor = useMemo(
    () => categoryFactors.find((f) => f.activity_type === activityType) || categoryFactors[0],
    [categoryFactors, activityType]
  );

  const handleCategoryChange = (newCat: ActivityCategory) => {
    setCategory(newCat);
    const first = factors.find((f) => f.category === newCat);
    if (first) {
      setActivityType(first.activity_type);
      setUnit(first.unit);
    }
    setPreviewKg(null);
  };

  const handleActivityTypeChange = (newType: string) => {
    setActivityType(newType);
    const found = factors.find((f) => f.activity_type === newType);
    if (found) {
      setUnit(found.unit);
    }
    setPreviewKg(null);
  };

  const buildMetadata = () => {
    const meta: Record<string, unknown> = {};
    if (category === 'energy' && activityType === 'electricity') {
      meta.country = countryCode.trim().toLowerCase() || 'in';
    }
    if (category === 'transportation' && activityType.startsWith('flight')) {
      if (depAirport.trim()) meta.departure_airport = depAirport.trim().toUpperCase();
      if (destAirport.trim()) meta.destination_airport = destAirport.trim().toUpperCase();
    }
    return meta;
  };

  const handlePreview = async () => {
    const qty = Number(quantity);
    if (!Number.isFinite(qty) || qty <= 0) {
      showToast('Please enter a positive quantity greater than 0.', 'error');
      return;
    }
    try {
      const res = await calculationsApi.preview({
        category,
        activity_type: activityType,
        quantity: qty,
        unit,
      });
      setPreviewKg(res.calculation.co2e_kg);
    } catch (err) {
      showToast(err instanceof Error ? err.message : 'Preview failed.', 'error');
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const qty = Number(quantity);
    if (!Number.isFinite(qty) || qty <= 0) {
      showToast('Quantity must be greater than zero.', 'error');
      return;
    }
    setSubmitting(true);
    try {
      const res = await activitiesApi.create({
        category,
        activity_type: activityType,
        quantity: qty,
        unit,
        activity_date: activityDate,
        notes: notes.trim(),
        metadata: buildMetadata(),
        verify_external: verifyExternal,
      });
      setLastLogged({
        activity: res.activity,
        external: res.activity.external_estimate,
      });
      setPreviewKg(res.activity.co2e_kg);
      setNotes('');
      showToast(
        `Logged ${res.activity.label}: ${res.activity.co2e_kg.toFixed(2)} kg CO₂e`,
        'success'
      );
    } catch (err) {
      showToast(err instanceof Error ? err.message : 'Failed to log activity.', 'error');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="max-w-3xl mx-auto space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Track Daily Activity</h1>
        <p className="text-sm text-slate-500">
          Log transportation, food, or household energy usage to compute accurate CO₂e emissions.
        </p>
      </div>

      {/* Category Tabs */}
      <div className="grid grid-cols-3 gap-3">
        {CATEGORY_TABS.map(({ id, label, icon: Icon }) => (
          <button
            key={id}
            type="button"
            onClick={() => handleCategoryChange(id)}
            className={`flex items-center justify-center gap-2 rounded-2xl border p-3.5 text-sm font-semibold transition-all ${
              category === id
                ? 'border-emerald-600 bg-emerald-50 text-emerald-800 shadow-xs'
                : 'border-slate-200 bg-white text-slate-600 hover:bg-slate-50'
            }`}
          >
            <Icon className="w-4 h-4" />
            <span className="hidden sm:inline">{label}</span>
          </button>
        ))}
      </div>

      <form
        onSubmit={handleSubmit}
        className="rounded-2xl border border-slate-200 bg-white p-6 shadow-xs space-y-5"
      >
        <div className="grid sm:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-slate-700">Activity Type</label>
            <select
              value={activityType}
              onChange={(e) => handleActivityTypeChange(e.target.value)}
              className="mt-1.5 block w-full rounded-xl border border-slate-300 px-3.5 py-2.5 text-sm bg-white focus:border-emerald-500 focus:outline-none"
            >
              {categoryFactors.map((f) => (
                <option key={f.activity_type} value={f.activity_type}>
                  {f.label} ({f.factor} kg CO₂e/{f.unit})
                </option>
              ))}
            </select>
          </div>

          <div>
            <label className="block text-sm font-medium text-slate-700">Activity Date</label>
            <input
              type="date"
              required
              value={activityDate}
              onChange={(e) => setActivityDate(e.target.value)}
              className="mt-1.5 block w-full rounded-xl border border-slate-300 px-3.5 py-2.5 text-sm focus:border-emerald-500 focus:outline-none"
            />
          </div>
        </div>

        <div className="grid sm:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-slate-700">Quantity</label>
            <input
              type="number"
              step="any"
              min="0.01"
              required
              value={quantity}
              onChange={(e) => setQuantity(e.target.value)}
              className="mt-1.5 block w-full rounded-xl border border-slate-300 px-3.5 py-2.5 text-sm focus:border-emerald-500 focus:outline-none"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-slate-700">Unit</label>
            <select
              value={unit}
              onChange={(e) => setUnit(e.target.value)}
              className="mt-1.5 block w-full rounded-xl border border-slate-300 px-3.5 py-2.5 text-sm bg-white focus:border-emerald-500 focus:outline-none"
            >
              {(selectedFactor?.supported_units || [unit]).map((u) => (
                <option key={u} value={u}>
                  {u}
                </option>
              ))}
            </select>
          </div>
        </div>

        {/* Category-specific contextual fields */}
        {category === 'transportation' && activityType.startsWith('flight') && (
          <div className="grid sm:grid-cols-2 gap-4 rounded-xl bg-slate-50 p-4 border border-slate-200">
            <div>
              <label className="block text-xs font-medium text-slate-700">
                Departure Airport (3-letter IATA, optional)
              </label>
              <input
                type="text"
                maxLength={3}
                value={depAirport}
                onChange={(e) => setDepAirport(e.target.value)}
                placeholder="DEL"
                className="mt-1 block w-full rounded-lg border border-slate-300 px-3 py-2 text-sm uppercase"
              />
            </div>
            <div>
              <label className="block text-xs font-medium text-slate-700">
                Destination Airport (3-letter IATA, optional)
              </label>
              <input
                type="text"
                maxLength={3}
                value={destAirport}
                onChange={(e) => setDestAirport(e.target.value)}
                placeholder="BOM"
                className="mt-1 block w-full rounded-lg border border-slate-300 px-3 py-2 text-sm uppercase"
              />
            </div>
          </div>
        )}

        {category === 'energy' && activityType === 'electricity' && (
          <div className="rounded-xl bg-slate-50 p-4 border border-slate-200">
            <label className="block text-xs font-medium text-slate-700">
              Grid Region Code (default: IN for India CEA factor)
            </label>
            <input
              type="text"
              maxLength={2}
              value={countryCode}
              onChange={(e) => setCountryCode(e.target.value)}
              placeholder="in"
              className="mt-1 block w-32 rounded-lg border border-slate-300 px-3 py-2 text-sm uppercase"
            />
          </div>
        )}

        <div>
          <label className="block text-sm font-medium text-slate-700">Notes (optional)</label>
          <input
            type="text"
            maxLength={300}
            value={notes}
            onChange={(e) => setNotes(e.target.value)}
            placeholder="e.g., Office commute, dinner, monthly AC usage"
            className="mt-1.5 block w-full rounded-xl border border-slate-300 px-3.5 py-2.5 text-sm focus:border-emerald-500 focus:outline-none"
          />
        </div>

        {(activityType === 'electricity' || activityType.startsWith('flight')) && (
          <label className="flex items-center gap-2.5 text-xs text-slate-600 cursor-pointer">
            <input
              type="checkbox"
              checked={verifyExternal}
              onChange={(e) => setVerifyExternal(e.target.checked)}
              className="rounded border-slate-300 text-emerald-600 focus:ring-emerald-500"
            />
            <ShieldCheck className="w-4 h-4 text-emerald-600" />
            <span>
              Also request Carbon Interface API external comparison (if configured &amp; region supported)
            </span>
          </label>
        )}

        {selectedFactor && (
          <div className="rounded-xl bg-emerald-50/70 border border-emerald-200 p-3.5 text-xs text-emerald-900">
            <span className="font-semibold">Factor Source:</span> {selectedFactor.source} (
            {selectedFactor.geography}) — {selectedFactor.factor} kg CO₂e / {selectedFactor.unit}
          </div>
        )}

        <div className="flex flex-wrap items-center gap-3 pt-2">
          <button
            type="button"
            onClick={handlePreview}
            className="inline-flex items-center gap-2 rounded-xl border border-slate-300 bg-white px-4 py-2.5 text-sm font-semibold text-slate-700 hover:bg-slate-50"
          >
            <Calculator className="w-4 h-4" />
            Preview CO₂e
          </button>

          <button
            type="submit"
            disabled={submitting}
            className="inline-flex items-center gap-2 rounded-xl bg-emerald-600 px-5 py-2.5 text-sm font-semibold text-white hover:bg-emerald-700 disabled:opacity-60"
          >
            {submitting && <Loader2 className="w-4 h-4 animate-spin" />}
            Save Activity
          </button>

          {previewKg !== null && (
            <span className="ml-auto text-sm font-bold text-emerald-700">
              Estimated: {previewKg.toFixed(2)} kg CO₂e
            </span>
          )}
        </div>
      </form>

      {lastLogged && (
        <div className="rounded-2xl border border-emerald-200 bg-emerald-50 p-5 space-y-2">
          <div className="flex items-center gap-2 text-emerald-800 font-semibold text-sm">
            <CheckCircle2 className="w-5 h-5" />
            Activity Saved: {lastLogged.activity.label} — {lastLogged.activity.co2e_kg.toFixed(2)} kg CO₂e
          </div>
          <p className="text-xs text-emerald-700">
            Calculation method: {lastLogged.activity.calculation_source} ({lastLogged.activity.factor_source})
          </p>
          {lastLogged.external && (
            <p className="text-xs text-slate-700 bg-white/80 rounded-lg p-2.5 border border-emerald-200">
              <strong>External API ({lastLogged.external.status}):</strong>{' '}
              {lastLogged.external.carbon_kg !== undefined
                ? `${lastLogged.external.carbon_kg} kg CO₂e (${lastLogged.external.source})`
                : lastLogged.external.message}
            </p>
          )}
        </div>
      )}
    </div>
  );
};
